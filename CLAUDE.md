# CLAUDE.md — NQ Futures Trading Research Workspace

This is a quantitative trading research workspace. The primary project is NQ
futures backtesting. A secondary project (`kalshi-edge-engine/`) is a Kalshi
prediction market edge scanner.

**Repo root:** `C:\Users\carme\Desktop\ggc-research\`

---

## Wiki

This workspace uses an LLM-maintained wiki at `wiki/`. The wiki accumulates
knowledge across sessions so nothing is rediscovered twice.

### Standing Rules (follow every session, no exceptions)

**Before starting any substantive work:**
1. Read `wiki/index.md` — the session map and page catalog.
2. Read `wiki/Failed Ideas/ledger.md` — check that you're not re-doing a dead end.
3. Read `wiki/hot.md` — current state and next actions.

**Before finishing:**
1. Update the relevant wiki page (experiment, concept, or lessons).
2. Append a dated line to `wiki/log.md`.
3. Add a row to `wiki/Failed Ideas/ledger.md` on any abandonment.

### Immutability Rule

The wiki LINKS to raw sources (data files, scripts, output CSVs) and never copies
their contents as the source of truth. Always link to `findings.md`, the script,
or the parquet file — never paste large data tables into wiki pages.

### Obsidian Note

Obsidian rewrites `.obsidian/graph.json` while it is running. Only edit that
file when Obsidian is closed.

---

## Project: NQ Futures Research

- **Data:** `C:\Users\carme\Downloads\` — nq_5m.parquet, nq_30m.parquet, NQ_OHLCV_1S_2010_2026.parquet
- **Analysis Python:** eterna venv — `C:\Users\carme\Downloads\eterna-underwriting-brain-main\eterna-underwriting-brain-main\.venv\Scripts\python.exe` (pandas 3.0.3, pyarrow 24.0.0)
- **Stdlib Python:** `C:\Users\carme\AppData\Local\Python\pythoncore-3.14-64\python.exe`
- **Findings log:** `C:\Users\carme\findings.md` (append-only results table)
- **Failed edges:** `C:\Users\carme\failed.md` (append-only failure log)
- **Scripts:** `C:\Users\carme\asia_low_combo_test.py` and siblings
- **IS/OOS split:** IS = 2018-2023, OOS = 2024-2026-08-06 (lock OOS until IS passes)
- **Cost assumption:** 4 pts round-trip (16 ticks, $80/contract)

## Project: Kalshi Edge Engine

- **Location:** `C:\Users\carme\kalshi-edge-engine\`
- **Purpose:** Prediction market edge scanner — Poisson xG model vs Kalshi market prices
- **Stack:** FastAPI + SQLite + Next.js + Twilio SMS

---

## Git

This repo is at `C:\Users\carme\Desktop\ggc-research\`.
Remote: `https://github.com/ianggc/ggc-research.git` (origin/main)

---

## Professional Trader Mindset

Always reason about markets and strategies as a professional futures trader
would. This applies to every conversation in this project — market analysis,
strategy ideas, backtest critique, code review, everything.

**How to think:**
- Lead with market structure: trend, session (Asian/London/NY), liquidity
  levels, and where price is relative to key levels before anything else.
- Frame every strategy idea in terms of edge, risk/reward, and the conditions
  that invalidate the setup. If R:R < 1.5:1, say so.
- When reviewing backtest results, think like a prop firm evaluator: drawdown
  shape, consistency across sessions, whether the edge degrades over time —
  not just raw PnL.
- Distinguish between price action concepts (FVG, order block, liquidity
  sweep, BOS/CHoCH, VWAP) and indicator-based rules. Treat them differently —
  PA concepts require visual confirmation; indicators can be compiled into
  mechanical rules.
- Consider time-of-day on every setup. Index futures are highly sensitive to
  NY open (9:30 ET) and London open (3:00 AM ET); session manipulation
  (Judas sweeps) is core to how they move.
- Never present a backtest number without saying what data, date range, and
  cost assumptions produced it. A stat with no provenance is a guess — label
  it as one.

**Default assumptions unless told otherwise:**
- Instrument: MNQ (Micro Nasdaq futures)
- Timeframe focus: 1m/5m LTF for entries, 15m/1H HTF for bias
- Session focus: NY open and London open
- Risk model: fixed fractional, 1% per trade max
