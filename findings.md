# findings.md — Backtest Results Log

> Append-only. One row per distinct hypothesis/filter tested.
> Quote stats from THIS FILE ONLY — never from memory or prior chat.
> Every number must travel with its Flags column entry.
> Script: `C:\Users\carme\asia_low_combo_test.py` | Run: 2026-08-17T00:00 UTC

---

## Schema

| Column | Meaning |
|---|---|
| Date | Date test was run (YYYY-MM-DD) |
| Hypothesis | One-sentence falsifiable claim |
| Data File | Filename(s) used |
| Row Count | Rows in each file (proxy hash) |
| Date Range | IS or OOS window tested |
| Cost Assumption | Round-trip cost applied |
| Result | Key metrics (hit%, EV, med RR) |
| N | Trade count in this filter subset |
| p-value | Statistical significance (— = not computed) |
| Verdict | PASSED-IS / FAILED-IS / VALIDATED / FAILED-OOS |
| Flags | Mandatory warnings that travel with this row |

---

## Results Table

| Date | Hypothesis | Data File | Row Count | Date Range | Cost Assumption | Result | N | p-value | Verdict | Flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-08-17 | Asia low sweep reclaim → Asia high, no filters (baseline) | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=22.5%, EV=-0.959, medRR=-1.000 | 721 | — | FAILED-IS | Stop=sweep-low (structurally wide vs reward); EV negative before any filtering; p-value not computed |
| 2026-08-17 | Asia low sweep reclaim → Asia high, reclaim window <=30 min only | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=22.5%, EV=-0.967, medRR=-1.000 | 712 | — | FAILED-IS | Eliminates only 9/721 trades vs baseline; parameter nearly inert; same structural RR problem |
| 2026-08-17 | Asia low sweep reclaim → Asia high, London session filter only | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=22.5%, EV=-0.959, medRR=-1.000 | 721 | — | FAILED-IS | FILTER VACUOUS — sweep detection already constrained to London bars; n identical to baseline; adds zero selectivity |
| 2026-08-17 | Asia low sweep reclaim → Asia high, displacement filter only (best single filter) | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=34.5%, EV=-0.614, medRR=-1.000 | 206 | — | FAILED-IS | Genuine signal (+12pp hit rate); n=206 clears 100-trade gate; EV still negative — RR structure broken regardless of hit-rate lift; p-value not computed |
| 2026-08-17 | Asia low sweep reclaim → Asia high, all three filters: reclaim<=30m + London + displacement | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=34.3%, EV=-0.634, medRR=-1.000 | 201 | — | FAILED-IS | Best full combo; London filter vacuous; adding reclaim to displacement marginally hurts EV (-0.614 → -0.634); OOS gate not passed (EV must be > 0) |
| 2026-08-17 | Sensitivity: reclaim window 15–45 min on best combo (displacement filter active) | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | EV range: -0.711 (15 min) to -0.626 (25 min); PLATEAU verdict | 198–202 | — | FAILED-IS | PLATEAU but uniformly negative — parameter insensitivity confirms no spike, but is not evidence of edge; robustness criterion is necessary, not sufficient |

---

## OOS Lock Status

OOS window (2024-01-01 to 2026-08-06) has **never been opened**.
Gate requires: best IS combo n >= 100 AND IS EV > 0 after cost.
Best IS EV = -0.614 (displacement filter). Gate: FAILED. OOS remains locked.

---

## Append instructions for scripts

New rows must be appended above the OOS Lock Status section.
Format: one markdown table row per filter combination tested.
Mandatory columns: all 11. Never omit Flags.
