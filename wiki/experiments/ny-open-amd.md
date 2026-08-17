---
type: experiment
hypothesis: "Price accumulates a premarket range (06:00-09:30 ET), manipulates one side in the first 30 min after NY open, then distributes to the opposite extreme"
status: FAILED-IS
updated: 2026-08-17
---

# NY Open AMD — Accumulation, Manipulation, Distribution (H3)

## Hypothesis

The NY open (09:30 ET) is the highest-volume session transition of the day.
Algorithms raid obvious premarket highs or lows to harvest stop orders before the
real directional move. The manipulation leg (sweep + fast reclaim) is the tell —
whoever got stopped out funded the distribution leg.

**Predecessor context:** This is a separate hypothesis from [[asia-low-sweep-combo]] (H1/H2),
which targets the London open. H3 targets the NY open with the same AMD logic but
applied to the premarket range instead of the Asia session range.

## Setup

- **Data:** `nq_5m_clean.parquet`
- **IS window:** 2018-01-01 to 2023-12-31
- **OOS window:** 2024-01-01 to 2026-08-06 — **LOCKED; never opened**
- **Cost:** 4.0 pts round-trip (16 ticks)
- **Premarket range:** 06:00-09:30 ET high/low (same calendar date)
- **Manipulation window:** 09:30-10:00 ET (baseline; sensitivity-swept at 15/30/45 min)
- **Sweep:** first 5m bar in manipulation window with low < pm_low (LONG) or high > pm_high (SHORT)
- **Entry:** Close of first 5m bar that closes back inside premarket range after sweep
- **Stop:** Sweep extreme + 2 ticks (0.5 pts) beyond range boundary
- **Target:** Opposite side of premarket range
- **Both directions valid:** sweep low → long to pm_high; sweep high → short to pm_low

## IS Results

| Metric | All | Long | Short |
|---|---|---|---|
| N | 1171 | 571 | 600 |
| Hit rate | 37.1% | 34.7% | 39.5% |
| Avg R | -0.298 | -0.382 | -0.219 |
| Median R | -1.098 | -1.103 | -1.097 |
| Profit factor | 0.87 | 0.77 | 0.97 |
| Max drawdown | -7483.5pts | -4853.8pts | -2734.2pts |

IS gate: n=1171 PASS, EV=-0.298 FAIL — **GATE FAILED — OOS locked**

## Direction Split

| Direction | N | Hit | AvgR | PF | MaxDD |
|---|---|---|---|---|---|
| Long (swept low) | 571 | 34.7% | -0.382 | 0.77 | -4853.8pts |
| Short (swept high) | 600 | 39.5% | -0.219 | 0.97 | -2734.2pts |

## Day-of-Week Split

| Day | N | Hit | AvgR | PF |
|---|---|---|---|---|
| Mon | 220 | 42.7% | -0.303 | 0.94 |
| Tue | 242 | 39.7% | -0.212 | 0.90 |
| Wed | 256 | 35.5% | -0.392 | 0.83 |
| Thu | 236 | 35.6% | -0.243 | 0.97 |
| Fri | 217 | 32.3% | -0.341 | 0.72 |

## Sensitivity (manipulation window)

| Window | N | Hit | AvgR |
|---|---|---|---|
| 15 min | 1073 | 38.6% | -0.267 |
| 30 min | 1171 | 37.1% | -0.298 |
| 45 min | 1219 | 36.7% | -0.299 |

Plateau: YES (15min dev=10.6%, 45min dev=0.1%)

## OOS Results

**NOT RUN.** OOS window locked until IS gate passes (n >= 100 AND EV > 0).

## Verdict

**NO EDGE (IS).** IS EV negative after 4pt cost. OOS locked. See findings.md.

## Source Files

- Script: `C:\Users\carme\ny_open_amd_test.py`
- Findings: [[../../findings]] (repo root)
- Decisions: [[../../decisions]] (repo root)
