---
type: experiment
hypothesis: "Fixed stop (10pt below entry) + fixed 2R target decouples RR from Asia range size, producing positive IS expectancy where market-determined stop failed"
status: PENDING
updated: 2026-08-17
---

# Asia Reversal — Fixed Stop / Fixed Target (H2)

## Hypothesis

A fixed stop of 10 points below entry filters out deep sweeps where selling pressure
is likely genuine, and a fixed 2R (20pt) target decouples reward from Asia range size.
Together these should produce positive expectancy where H1's market-determined stop failed.

**Predecessor:** [[asia-low-sweep-combo]] — H1 retired after two tests both FAILED-IS.
Root cause was structural: market-determined stop (sweep wick depth) often exceeded
bounded reward (Asia high). See [[../lessons#L1]].

## Setup

- **Data:** `nq_5m_clean.parquet` + `nq_30m_clean.parquet` (OneDrive Desktop/ggc-research/)
- **IS window:** 2018-01-01 to 2023-12-31
- **OOS window:** 2024-01-01 to 2026-08-06 — **LOCKED; do not touch until IS passes**
- **Cost:** 4.0 pts round-trip (16 ticks)
- **Entry:** Close of first 5m bar closing above Asia low within 30 min of sweep bar (London session only)
- **Stop:** Fixed — 10 points below entry price
- **Target:** Fixed — 2R above entry (20 points above entry)
- **Break-even hit rate at 2R:** 33.3% (vs ~5:1 RR required for H1 at 16.4% hit rate)

## What Changed from H1

| Dimension | H1 | H2 |
|---|---|---|
| Stop | sweep_bar_low − 0.5 pts (variable) | entry − 10 pts (fixed) |
| Target | Asia session high (variable) | entry + 20 pts (fixed, 2R) |
| RR | Variable — depends on sweep depth and Asia range | Fixed 2:1 gross |

## Planned Tests

1. IS filter combinations (London only, reclaim ≤30 min, both)
2. Sensitivity sweep: stop ±25% (7.5 pt and 12.5 pt) + target ±25% (15 pt and 25 pt)
3. OOS (one-shot) — only if IS n ≥ 100 AND IS EV > 0

## IS Results

_Not yet run._

## Sensitivity Results

_Not yet run._

## OOS Results

**NOT RUN.** OOS window locked until IS gate passes.

## Verdict

_Pending._

## Source Files

- Script: (to be created — `C:\Users\carme\asia_reversal_fixed_stop.py`)
- Findings: [[../../findings]] (repo root)
- Decisions: [[../../decisions]] (repo root)
