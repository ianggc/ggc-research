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
