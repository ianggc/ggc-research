---
type: concept
updated: 2026-08-17
---

# Asia Session Sweep

## Definition

A **sweep** of the Asia session low (or high) occurs when price, during a
subsequent session (typically London), trades through the Asia session's
extreme — taking out resting orders — before reversing.

**Asia session window (ET, DST-aware):** 18:00 to 00:00 (prior calendar day 18h to midnight)

**Trade-date convention:** Asia bars with ET hour >= 18 belong to the NEXT
calendar date (the date of the London and NY sessions they precede).

## Detection (in code)

```python
# Asia range per trade date (from 30m data)
asia_range = df30[df30['session'] == 'asia'].groupby('trade_date').agg(
    asia_high=('high', 'max'),
    asia_low=('low', 'min')
)

# Sweep: first 5m London bar with low < asia_low
swept = london_bars['low'] < asia_lo
```

## Reclaim

A **reclaim** of the Asia low occurs when price re-enters the Asia range from
below: first 5m bar that closes >= Asia low after the sweep bar.

- **Entry:** close of the reclaim bar
- **Sweep low:** minimum low of all bars from first sweep bar to reclaim bar

## Related

- [[displacement]] — filter often applied with sweeps
- [[rr-expectancy]] — why sweep-low stops produce poor RR
- [[../experiments/asia-low-sweep-combo]] — first test of this setup
