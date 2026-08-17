---
name: market-week
description: Pull fresh market intel (news, X/FinTwit chatter, Reddit, Polymarket odds) and produce a weekly market analysis for index futures as clean tables — economic calendar (red folders), macro/Fed regime, oil/geopolitics, sentiment, and a trading game plan. Also answers "what's the lean for tomorrow / this week, bullish or bearish?". Invoke when the user types /market-week, "market analysis for this week", "what's the news to watch", "where's the market going", "bullish or bearish this week/tomorrow", or "what side is the market leaning".
---

# market-week

Produces a fast, table-first market read for the week ahead, framed for an
index-futures trader. Output is ALWAYS tables + a one-line bottom-line lean —
dense, minimal fluff.

## Defaults — edit these three lines to fit your trading

- **Instrument:** NQ (E-mini Nasdaq futures); MNQ for sizing.
- **Timeframes:** 5m entries / 30m bias.
- **Sessions:** London open (00:00–06:00 ET) and NY AM (06:00–12:00 ET).

## Operating rules

- **Always pull fresh data** — never answer from memory or prior chats. News and
  odds move daily; a stale number is worse than no number.
- **Cite every source inline** at the bottom as markdown links (the `Sources:` list).
- **Trader's mindset:** lead with market structure, Fed regime, session,
  oil/geopolitics. Frame trades in edge / R:R / invalidation.
- **Keep it simple.** Tables over prose. One bottom-line sentence with a lean.

## Step 1 — Read local macro context (free, instant)

Read `.claude/macro_context.json` (Polymarket macro odds — Fed cuts, FOMC
decision, tariffs, geopolitics). The SessionStart hook refreshes it each time
Claude Code opens. If missing/empty, run:
`python .claude/tools/social_research.py polymarket`

Pull from it: Fed-cut odds for the year, next FOMC decision odds, any live
geopolitical markets (oil/straits, tariffs, elections, etc.).

## Step 2 — Fan out web searches (run in parallel, single message)

If WebSearch/WebFetch are deferred tools in your setup, load them via
ToolSearch first (`select:WebSearch,WebFetch`). Then fire these in parallel,
swapping in the current week's dates:

1. `economic calendar week of <Mon date> <year> high impact red folder events`
2. `stock market outlook week of <date> S&P 500 Nasdaq forecast`
3. `<key US data print this week, e.g. PCE/CPI/NFP> <month year> consensus expectation`
4. `<live geopolitical driver, e.g. oil supply / tariffs> <month year> latest`
5. `Nasdaq S&P 500 traders <month year> sentiment <current Fed regime keyword>` —
   restrict to X/news (`allowed_domains: ["x.com","twitter.com"]` for the FinTwit pull).
   **Do NOT use WebSearch for Reddit — the crawler is blocked there (returns 400).**
   Pull Reddit via Step 2b instead.

Then `WebFetch` the freshest "stock market today <weekday date>" live page for
current futures levels (ES/NQ/YM direction) + the consensus on this week's print.

## Step 2b — Reddit sentiment (official read-only API)

Pull retail/trader sentiment from the trading subs via the bundled tool (NOT WebSearch):

```
python .claude/tools/social_research.py reddit "<this week's driver, e.g. PCE Fed rate hike Nasdaq>" --time week
```

Defaults to r/wallstreetbets, r/FuturesTrading, r/Daytrading, r/stocks, r/investing.
- If it returns `"error": "missing REDDIT_CLIENT_ID..."`, the keys aren't set yet —
  note "Reddit not configured" in the Sentiment table and lean on X/news. Do NOT
  silently drop the source; say it was unavailable.
- Cite the actual subreddit + score for any Reddit point you use.

Count the **red folders** (high-impact US events) — call the count out explicitly.

## Step 3 — Output these tables (in this order)

### 1. Economic calendar (flag red folders)
| Day | Event | Impact | Notes |
Use 🔴 high / 🟡 medium / 🟢 low-or-empty. Call out the red-folder count explicitly.

### 2. Backdrop / regime
| Factor | Status | Trade implication |
Rows: Fed stance, Polymarket rate odds, this week's key print + consensus,
oil/geopolitics, last week's tape.

### 3. Sentiment (X / Reddit / Substack)
| View | Argument | — 🐂 Bulls / 🐻 Bears / Net read.

### 4. Game plan (your instrument — entry TF / bias TF from Defaults)
| When | Plan | — open read, key structural levels (prior FOMC/event low = support,
record highs = resistance), Mon–Tue low-catalyst plan, event-day plan, risk/RR rule.

### 5. Bottom line
One sentence: the week's lean + the single thing that flips it.

## If asked "bullish or bearish (this week / tomorrow)?"

Give a **direction + rough conviction** (e.g. "bearish lean, ~60/40 down"), then a
small 2-column **Bearish vs Bullish** table of the live drivers, then how to trade
it on your instrument (lean direction, but name the level that invalidates it).
Always tie the near-term lean to the freshest catalyst (overnight futures gap +
latest geopolitical headline), not just the weekly setup. Be honest about
conviction — a quiet calendar day is usually "fade the edges," not a trend-day call.

## Notes

- This is research/analysis only — no orders, no strategy-file edits.
- Keep the table format consistent run to run.
- Convert any relative dates ("this week") to absolute in the output.
