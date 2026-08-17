---
type: concept
updated: 2026-08-17
---

# Displacement (ICT)

## Definition

In ICT (Inner Circle Trader) methodology, **displacement** is a large, impulsive
candle that breaks market structure and signals institutional participation. In
the context of Asia low sweep reversals, it is a bullish displacement confirming
the reversal from below the Asia low.

## Implementation (current)

A **bullish displacement bar** is any bullish 5m candle within the sweep-to-reclaim
window (extended +2 bars) where:

```python
body = abs(close - open)   # bullish: close > open
avg_body_20 = rolling(20-bar).mean(body)
displacement = body >= 2.0 * avg_body_20
```

A setup has displacement if **any** qualifying bar exists in that window.

## Signal Strength (from backtests)

- Displacement filter raised hit rate from 22.5% → 34.5% (+12pp) in IS 2018-2023
- This is genuine selectivity — not an artifact of session or reclaim filtering
- Did NOT overcome structural RR problem in [[../experiments/asia-low-sweep-combo]]
- Recommended: **keep this filter** in future tests once stop placement is fixed

## Caveats

- The 2x multiplier threshold is arbitrary — not validated via parameter sweep
- The 20-bar rolling window may lag at session open
- Only bullish displacement is checked (consistent with expecting a bullish reversal)

## Related

- [[asia-session-sweep]]
- [[../lessons#L3]]
