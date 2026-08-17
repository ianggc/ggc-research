---
type: lessons
updated: 2026-08-17
---

# Lessons — Cross-Cutting Synthesis

> What has been learned that applies across multiple experiments.
> Update this when a finding generalizes beyond a single backtest.

---

## L1 — Stop placement drives RR more than filter selection (2026-08-17)

**Source:** [[experiments/asia-low-sweep-combo]]

When the stop is anchored to the sweep low (a market-determined distance), the
risk can greatly exceed the reward (Asia range). Even with a 34.5% hit rate
(achieved by the displacement filter), positive expectancy requires ~3.4:1 gross
RR — which the sweep-low stop structure cannot reliably deliver.

**Implication:** Test fixed-dollar or fixed-tick stops rather than swing-low stops
whenever the reward is bounded (e.g., targeting a prior session extreme).

---

## L2 — The "London session" filter is vacuous when sweeps are already detected in London bars (2026-08-17)

**Source:** [[experiments/asia-low-sweep-combo]]

Because the sweep-detection code already constrains the 5m scan to London session
bars, the `london_session` post-filter adds zero selectivity (n=721 vs n=721 for
no_filter). This is a coding-level redundancy, not a market signal.

**Implication:** Confirm that session filters actually exclude trades before
crediting them with improving metrics.

---

## L3 — Displacement is the only filter with genuine signal, but it's not enough alone (2026-08-17)

**Source:** [[experiments/asia-low-sweep-combo]]

Displacement (bullish 5m candle with body >= 2x rolling-20-bar avg during the
sweep window) lifted hit rate from 22.5% to 34.5% (+12pp) — real selectivity.
But it couldn't overcome the structural RR problem (median RR = -1.000 across all
combos). It should be kept as a filter in future tests once stop placement is fixed.

**Implication:** Displacement is a valid signal. Re-test it with a fixed-stop structure.

---

## L4 — Sensitivity plateau ≠ robustness when EV is uniformly negative (2026-08-17)

**Source:** [[experiments/asia-low-sweep-combo]]

The reclaim window sensitivity sweep (15–45 min) showed a flat EV of ~-0.63 to -0.71
across the whole range. This is a PLATEAU, but it's a plateau of losses — not
evidence of a robust edge, just evidence that the reclaim-window parameter
doesn't matter much when the fundamental structure is broken.

**Implication:** A sensitivity plateau is necessary but not sufficient for edge validation.
