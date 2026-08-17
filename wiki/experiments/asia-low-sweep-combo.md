---
type: experiment
hypothesis: "Swept Asia low + fast reclaim (<=30 min) + London session + displacement produces meaningfully better reversal-to-Asia-high outcomes than any single filter alone"
status: FAILED-IS
updated: 2026-08-17
---

# Asia Low Sweep — Combination Filter Test

## Hypothesis

A swept Asia low followed by fast reclaim (<=30 min) AND occurring in the London
session AND with displacement present produces meaningfully better reversal
outcomes (higher hit rate, positive expectancy) than any single filter alone.

## Setup

- **Data:** `nq_30m.parquet` + `nq_5m.parquet` (2010-07-07 to 2026-08-06, UTC)
- **IS window:** 2018-01-01 to 2023-12-31 (721 setups)
- **OOS window:** 2024-01-01 to 2026-08-06 — **LOCKED; never opened**
- **Cost:** 4.0 pts round-trip per trade (16 ticks; conservative prop-firm baseline)
- **Entry:** Close of first 5m bar that closes >= Asia low after sweep (reclaim bar)
- **Stop:** Sweep low (lowest low from first sweep bar to reclaim bar)
- **Target:** Asia high
- **Win condition:** Price hits Asia high before sweep low after entry (London + NY AM window)
- **Session conversion:** UTC -> ET via `America/New_York` (DST-aware)
- **Displacement:** Any bullish 5m bar from sweep to reclaim+2 with body >= 2x rolling-20-bar avg body

## IS Results (2018–2023, n=721 baseline)

| Combo | n | Hit% | Med RR | EV (after 4pt cost) |
|---|---|---|---|---|
| no_filter | 721 | 22.5% | -1.000 | -0.959 |
| reclaim<=30m | 712 | 22.5% | -1.000 | -0.967 |
| london_session | 721 | 22.5% | -1.000 | -0.959 |
| displacement | 206 | 34.5% | -1.000 | -0.614 |
| reclaim+london | 712 | 22.5% | -1.000 | -0.967 |
| reclaim+displacement | 201 | 34.3% | -1.000 | -0.634 |
| london+displacement | 206 | 34.5% | -1.000 | -0.614 |
| reclaim+london+displacement | 201 | 34.3% | -1.000 | -0.634 |

**Note:** `london_session` filter is vacuous here — sweep detection already constrains to
London bars, so n is identical to no_filter. See [[../lessons#L2]].

## Sensitivity (reclaim window, displacement filter active, IS only)

| Reclaim <= (min) | n | Hit% | Med RR | EV |
|---|---|---|---|---|
| 15 | 198 | 34.3% | -1.000 | -0.711 |
| 22 | 198 | 34.3% | -1.000 | -0.711 |
| 25 | 200 | 34.5% | -1.000 | -0.626 |
| **30 (baseline)** | **201** | **34.3%** | **-1.000** | **-0.634** |
| 38 | 201 | 34.3% | -1.000 | -0.634 |
| 45 | 202 | 34.2% | -1.000 | -0.636 |

**Verdict: PLATEAU** — but a plateau of uniformly negative EV. The reclaim window
parameter does not matter because the fundamental structure is broken. See [[../lessons#L4]].

## OOS Results

**NOT RUN.** IS gate requires n >= 100 AND EV > 0. Best IS combo (displacement,
EV=-0.614) failed the EV>0 criterion. OOS window was never unlocked.

## Verdict

**NO EDGE.** All 8 filter combinations — individually and combined — produce
negative expectancy after 4-point round-trip cost in the IS window. The root
cause is structural: the stop (entry-to-sweep-low) is market-determined and
frequently exceeds the reward (entry-to-Asia-high), requiring ~3.4:1 gross RR at
a 22.5% hit rate to break even. Displacement improves hit rate by 12pp but
cannot overcome the RR deficit. Do not trade this setup as described.

## What to Try Next

1. **Fixed-tick stop** (e.g., 10 or 15 points below Asia low) to control risk independently of sweep depth.
2. **Fixed R-multiple target** (2R, 3R) instead of Asia high, to decouple reward from Asia range size.
3. **Re-test displacement filter** with improved stop structure — it has genuine signal.

## H1 Mechanic Test — decisions.md Stop (2026-08-17)

A second test used the stop defined in `decisions.md` (sweep_low − 0.5 pts) with
target = Asia high, on the clean data files. Results were worse:

| Combo | N | Hit | AvgR | PF | MaxDD |
|---|---|---|---|---|---|
| Baseline (no filters) | 1,091 | 21.7% | -0.599 | 0.89 | -5,725 pts |
| London only | 668 | 18.6% | -0.650 | 1.07 | -2,230 pts |
| Reclaim ≤30 min (any session) | 820 | 21.3% | -0.606 | 0.93 | -3,860 pts |
| London + reclaim ≤30 min | 476 | 16.4% | -0.722 | 0.98 | -2,002 pts |

Sensitivity sweep (±25% on reclaim window): PLATEAU (max deviation 5.3%) — uniformly negative.

**IS gate: FAILED.** OOS locked. H1 mechanic (market-determined stop + Asia high target) formally retired.
See [[../Failed Ideas/ledger]] and `findings.md` rows dated 2026-08-17 (nq_5m_clean).

**Root cause confirmed:** Wider stop (sweep_low − 0.5 pts) increases risk-per-trade without
improving win rate. The market-determined stop structure is the problem — not the filter choice.
See [[../lessons#L1]].

## Next Experiment

[[asia-reversal-fixed-stop]] — H2: fixed 10pt stop / 2R target. Same entry, decoupled RR.

## Source Files

- Script (H1 filter combos): `C:\Users\carme\asia_low_combo_test.py`
- Script (H1 mechanic test): `C:\Users\carme\asia_reversal_combo_test.py`
- Findings: [[../../findings]] (repo root)
- Failed log: `C:\Users\carme\failed.md`
