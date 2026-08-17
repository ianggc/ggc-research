"""
Social research tool: Polymarket macro context + Reddit sentiment for market prep.

Standalone, stdlib-only (no pip installs). Works on Python 3.9+.

Usage:
    python social_research.py polymarket [--keywords WORD,WORD,...]
    python social_research.py polymarket --raw        # full dump, no filter

    python social_research.py reddit "PCE inflation Fed rate hike"
    python social_research.py reddit "<query>" \
        --subreddits wallstreetbets,FuturesTrading,Daytrading,stocks --limit 15

Polymarket needs NO keys — it's a public endpoint.

Reddit uses official read-only OAuth (application-only). Create a free
'script'-type app at https://www.reddit.com/prefs/apps and set
REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET either as environment variables
or in a .env file sitting next to this script. No username/password needed
for public read. (The keyless reddit.com/search.json endpoint 403s under
any volume — don't bother with it.)

Output: JSON to stdout.
"""
import sys
import io
import os
import json
import base64
import argparse
import urllib.request
import urllib.parse
import urllib.error

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

# Terms that make a Polymarket event relevant to index-futures macro context.
# Tuned for NQ/ES (Fed, prints, tariffs, big tech). Edit for your instrument,
# or override at the CLI with --keywords.
_MACRO_KEYWORDS = [
    "fed", "fomc", "rate", "rates", "inflation", "cpi", "pce", "nfp", "payroll",
    "jobs", "unemployment", "nasdaq", "recession", "gdp", "earnings", "treasury",
    "yield", "tariff", "tariffs", "trump", "debt", "deficit", "powell",
    "microsoft", "apple", "nvidia", "meta", "alphabet", "amazon", "tesla",
]


def _fetch_polymarket(limit: int = 200) -> list:
    url = (
        "https://gamma-api.polymarket.com/events"
        f"?limit={limit}&active=true&order=volume&ascending=false&closed=false"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        events = json.load(resp)
    # Drop events whose end date has already passed
    from datetime import date
    today = date.today().isoformat()
    return [e for e in events if (e.get("endDate") or "9999")[:10] >= today]


def _filter_relevant(events: list, keywords: list) -> list:
    kw = [k.lower() for k in keywords]
    out = []
    for e in events:
        title = e.get("title", "").lower()
        desc = e.get("description", "").lower()
        if any(k in title or k in desc for k in kw):
            out.append(e)
    return out


def _format_event(e: dict) -> dict:
    markets = e.get("markets", [])
    outcomes = []
    for m in markets:
        outcomes.append({
            "outcome": m.get("groupItemTitle") or m.get("question") or "",
            "probability": round(float(m.get("lastTradePrice", 0) or 0), 3),
            "volume_usd": int(float(m.get("volume", 0) or 0)),
        })
    return {
        "title": e.get("title", ""),
        "volume_usd": int(float(e.get("volume", 0) or 0)),
        "end_date": (e.get("endDate") or "")[:10],
        "outcomes": outcomes,
        "url": f"https://polymarket.com/event/{e.get('slug', '')}",
    }


def cmd_polymarket(args):
    keywords = args.keywords.split(",") if args.keywords else _MACRO_KEYWORDS
    try:
        events = _fetch_polymarket()
    except Exception as exc:
        print(json.dumps({"error": str(exc)}))
        sys.exit(1)

    if not args.raw:
        events = _filter_relevant(events, keywords)

    result = {
        "source": "polymarket",
        "total_returned": len(events),
        "events": [_format_event(e) for e in events],
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))


# ── Reddit (official read-only OAuth, application-only) ──────────────────────

# Default trading/macro subreddits for sentiment pulls.
_DEFAULT_SUBREDDITS = [
    "wallstreetbets", "FuturesTrading", "Daytrading", "stocks", "investing",
]


def _load_env():
    """Make REDDIT_* vars visible. Real environment variables win; otherwise
    read a .env file next to this script (KEY=VALUE lines, # comments ok).
    Stdlib-only — no python-dotenv needed."""
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if not os.path.exists(env_path):
        return
    try:
        with open(env_path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, _, val = line.partition("=")
                key = key.strip()
                val = val.strip().strip('"').strip("'")
                os.environ.setdefault(key, val)
    except Exception:
        pass


def _reddit_token(client_id: str, client_secret: str, user_agent: str) -> str:
    """Fetch an application-only OAuth token (no user context, read-only)."""
    auth = base64.b64encode(f"{client_id}:{client_secret}".encode()).decode()
    body = urllib.parse.urlencode({"grant_type": "client_credentials"}).encode()
    req = urllib.request.Request(
        "https://www.reddit.com/api/v1/access_token",
        data=body,
        headers={"Authorization": f"Basic {auth}", "User-Agent": user_agent},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.load(resp)["access_token"]


def _fetch_reddit(query, subreddits, token, user_agent, limit, sort, time_filter):
    """Search Reddit via the authenticated oauth.reddit.com endpoint."""
    if subreddits:
        path = "/r/" + "+".join(subreddits) + "/search"
        restrict = "1"
    else:
        path = "/search"
        restrict = "0"
    qs = urllib.parse.urlencode({
        "q": query, "restrict_sr": restrict, "sort": sort,
        "t": time_filter, "limit": limit, "raw_json": 1,
    })
    req = urllib.request.Request(
        f"https://oauth.reddit.com{path}?{qs}",
        headers={"Authorization": f"bearer {token}", "User-Agent": user_agent},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.load(resp)
    return [c.get("data", {}) for c in data.get("data", {}).get("children", [])]


def _format_post(p: dict) -> dict:
    selftext = (p.get("selftext") or "").strip().replace("\n", " ")
    return {
        "title": p.get("title", ""),
        "subreddit": p.get("subreddit", ""),
        "score": int(p.get("score", 0) or 0),
        "num_comments": int(p.get("num_comments", 0) or 0),
        "created_utc": int(p.get("created_utc", 0) or 0),
        "url": "https://www.reddit.com" + p.get("permalink", ""),
        "excerpt": selftext[:300],
    }


def cmd_reddit(args):
    _load_env()
    client_id = os.environ.get("REDDIT_CLIENT_ID", "").strip()
    client_secret = os.environ.get("REDDIT_CLIENT_SECRET", "").strip()
    user_agent = os.environ.get(
        "REDDIT_USER_AGENT", "market-week-kit/1.0 social_research (by u/your_reddit_user)"
    ).strip()

    if not client_id or not client_secret:
        print(json.dumps({
            "source": "reddit",
            "error": "missing REDDIT_CLIENT_ID / REDDIT_CLIENT_SECRET",
            "hint": "Create a 'script' app at https://www.reddit.com/prefs/apps "
                    "and put the id+secret in a .env file next to this script.",
        }, indent=2))
        sys.exit(1)

    subreddits = (
        [] if args.all_reddit
        else (args.subreddits.split(",") if args.subreddits else _DEFAULT_SUBREDDITS)
    )
    try:
        token = _reddit_token(client_id, client_secret, user_agent)
        posts = _fetch_reddit(
            args.query, subreddits, token, user_agent,
            args.limit, args.sort, args.time,
        )
    except urllib.error.HTTPError as exc:
        print(json.dumps({
            "source": "reddit",
            "error": f"HTTP {exc.code} {exc.reason}",
            "hint": "401 = bad client_id/secret; 403/429 = rate-limited or bad User-Agent.",
        }, indent=2))
        sys.exit(1)
    except Exception as exc:
        print(json.dumps({"source": "reddit", "error": str(exc)}, indent=2))
        sys.exit(1)

    result = {
        "source": "reddit",
        "query": args.query,
        "subreddits": subreddits or "all",
        "total_returned": len(posts),
        "posts": sorted(
            [_format_post(p) for p in posts],
            key=lambda x: x["score"], reverse=True,
        ),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description="Social research: Polymarket + Reddit")
    sub = parser.add_subparsers(dest="cmd")

    pm = sub.add_parser("polymarket", help="Fetch macro-relevant Polymarket events")
    pm.add_argument("--keywords", default="", help="Comma-separated filter keywords (default: index-futures macro set)")
    pm.add_argument("--raw", action="store_true", help="Return all events without keyword filter")

    rd = sub.add_parser("reddit", help="Search Reddit (read-only OAuth) for sentiment")
    rd.add_argument("query", help="Search query")
    rd.add_argument("--subreddits", default="", help="Comma-separated subs (default: trading set)")
    rd.add_argument("--all-reddit", action="store_true", help="Search all of Reddit, not just the trading subs")
    rd.add_argument("--limit", type=int, default=15, help="Max posts (default 15)")
    rd.add_argument("--sort", default="relevance", choices=["relevance", "hot", "top", "new", "comments"])
    rd.add_argument("--time", default="month", choices=["hour", "day", "week", "month", "year", "all"])

    args = parser.parse_args()
    if args.cmd == "polymarket":
        cmd_polymarket(args)
    elif args.cmd == "reddit":
        cmd_reddit(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
