# decisions.md — Strategy Decisions Log

> Append-only. Documents validated or invalidated strategic decisions with the
> evidence behind them. Read before starting any new strategy work.

---

## Validated Strategy — Asia Reversal (London)

**Hypothesis:** Asia low gets raided for stops during London open. Fast reclaim signals sellers were absorbed, not real. Price continues toward Asia high.

**Structural reason:** Market makers raid stops below Asia session lows. Immediate reclaim means no genuine selling pressure — just liquidity harvested. Fast reclaim is the tell the raid is over.

**Entry:** Buy the first 5-min bar that closes above the Asia low, provided price reclaims within 30 minutes of the sweep bar.

**Stop:** Below the lowest wick of the sweep bar + 2 ticks.

**Target:** Asia session high.

**Filters (data-validated, 1,565 London sweeps, 2010-2026):**
- Session: London only (00:00-06:00 ET)
- Fast reclaim: ≤30 min back above Asia low
- Displacement: present within 30 min of sweep (weak positive, keep at low weight)
- Premium/discount: NO WEIGHT (killed by data, p=0.64 and p=0.81)

**Status:** Combination test complete (2026-08-17). IS: n=476, EV=-0.722 -- FAILED-IS. OOS remains locked. See findings.md for full results.

---

## Hypothesis 2 — Asia Reversal (London) Fixed Stop

**Hypothesis:** A fixed stop below entry decouples risk from sweep depth,
filtering out deep sweeps where selling pressure is likely genuine, producing
better risk-adjusted outcomes than a market-determined stop.

**Status:** Step 1 complete. Awaiting rule definition (Step 2).

**Entry:** Same as Hypothesis 1 — first 5-min bar closing above Asia low
within 30 min of sweep bar, London session only.

**Stop:** Fixed — 10 points below entry (to be sensitivity-swept at ±25%).

**Target:** Fixed — 2R (20 points above entry).

**What changed from H1:** Stop is no longer the sweep bar wick.
Target is no longer the Asia high. Both are now fixed multiples,
decoupled from session range size.

**Rationale for fixed values:** 10-point stop = ~2x typical 5-min ATR on NQ,
wide enough to survive noise. 2R target = minimum acceptable per blueprint
risk rules. Both to be sensitivity-swept.

**IS window:** 2018-01-01 to 2023-12-31 (same split, already locked).
**OOS window:** 2024-01-01 to 2026-08-06 (still locked).
