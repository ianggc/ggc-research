---
type: concept
updated: 2026-08-17
---

# RR, Expectancy, and Hit Rate

## Definitions

**Risk (R):** Distance from entry to stop, in points.

**Reward:** Distance from entry to target, in points.

**Gross RR:** `reward / risk` (before costs)

**Net RR per trade:**
- Win: `(reward - cost) / risk`
- Loss: `-(risk + cost) / risk = -(1 + cost/risk)`

**Expectancy (EV):** Mean net RR across all trades.
`EV = hit_rate * RR_win + (1 - hit_rate) * RR_loss`

**Median RR:** Median of per-trade net RR (more robust to outliers than mean).

## Break-Even Condition

For EV > 0 with flat cost `c` per trade and fixed gross RR `k`:
```
hit_rate > (1 + c/risk) / (k + 1 + c/risk)
```

At zero cost and gross RR = 3.44: break-even hit rate = ~22.5%
With 4pt cost and avg risk ~30pt: break-even hit rate ~75%+ (structurally impossible for this setup)

## Cost Convention

**4-point round-trip** = 16 ticks on NQ (1 tick = 0.25 pts = $5/contract).
Applied as a flat deduction from P&L, not split across entry/exit.

## Interpretation of Median RR = -1.000

When median RR is exactly -1.000, the median trade loses exactly 1R (approximately,
since loss RR = -(1 + 4/risk) which approaches -1.0 as risk grows large). This
indicates most trades are losses with large risk relative to the 4pt cost — meaning
cost is not the main problem; the win rate and RR structure are.

## Related

- [[asia-session-sweep]] — why sweep-low stops create poor RR
- [[is-oos-split]] — how EV is evaluated across windows
- [[../lessons#L1]]
