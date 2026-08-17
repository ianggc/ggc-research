---
type: ledger
updated: 2026-08-17
---

# Failed Ideas Ledger

> **READ THIS BEFORE STARTING ANY NEW WORK.**
> Every idea that has been tested and abandoned lives here with the reason it failed.
> This prevents re-doing dead ends. If you're about to test something, search this
> table first.

| Date | Idea | Filters Tested | Best IS Result | Why It Failed | What to Try Instead |
|---|---|---|---|---|---|
| 2026-08-17 | Asia low sweep reversal to Asia high — swept low + fast reclaim + London + displacement | 8 combos (all singles, pairs, triple) | displacement: hit=34.5%, EV=-0.614, n=206 | All combos negative EV after 4pt cost. Stop (sweep-low) structurally too wide vs reward (Asia-range). London filter vacuous (sweeps already in London bars). Reclaim window insensitive (plateau -0.634 to -0.711 across 15-45 min). | Re-test with fixed-tick stop (10-15pt below Asia low) + fixed R-target (2R/3R) + keep displacement filter |
| 2026-08-17 | Asia Reversal H1 mechanic — market-determined stop (sweep_low−0.5pt) + Asia high target | London + reclaim ≤30 min; sensitivity ±25% | hit=16.4%, avgR=-0.722, n=476, PF=0.98; plateau dev <6% | Stop = variable (sweep wick depth). At 16.4% hit rate requires ~5:1 gross RR to break even after 4pt cost. Wider stop hurt hit rate (16.4% vs 22.5% prior test). Sensitivity plateau confirmed reclaim window is not the lever. Market-determined stop is the core defect. | H2: fixed 10pt stop / 2R target — see [[../experiments/asia-reversal-fixed-stop]] |
| 2026-08-17 | H3 NY open AMD — premarket range sweep+reclaim, sweep extreme+0.5pt stop, opposite-side target | Both directions; sensitivity 15/30/45 min | hit=37.1%, avgR=-0.298, n=1171, PF=0.87; shorts better (avgR=-0.219, PF=0.97); sensitivity PLATEAU dev<11% | Hit rate jumps to 37% (vs ~22% Asia) but market-determined stop (sweep extreme width) again too large vs bounded target (premarket range opposite side). At 37% hit rate need ~1.7:1 gross RR to break even after 4pt cost — most trades don't have it. Shorts slightly less bad. Same structural problem as H1. | Re-test with fixed R-stop/target; or filter by premarket range width to ensure RR is feasible |
| 2026-08-17 | H2 Asia Reversal fixed stop/target — London+reclaim<=30min, full 3x3 grid | stop=[7.5/10/12.5]pt x target=[15/20/25]pt | hit range 23-44%; avgR range -0.531 to -0.314; all 9 combos FAILED-IS | Fixed stop/target solved the variable-RR problem but hit rate (23-44%) never clears the break-even threshold (35-60% depending on combo). Best: stop=12.5pt/target=20pt, hit=38.7%, avgR=-0.314, BE=50.8% — still 12pp short. The London Asia low sweep + reclaim signal doesn't fire often enough at the right RR to be profitable after 4pt cost. | Add displacement filter (L3: genuine +12pp hit-rate lift) before next test — that lift could close the gap |
