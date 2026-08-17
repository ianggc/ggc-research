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
