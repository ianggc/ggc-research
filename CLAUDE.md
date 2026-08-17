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
To add a remote for cross-machine sync:
```powershell
git remote add origin <your-remote-url>
git push -u origin main
```
