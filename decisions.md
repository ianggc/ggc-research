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

**Status:** IS complete (2026-08-17). Baseline stop=10.0pt/target=20.0pt: n=473, EV=-0.404 — FAILED-IS. Full grid negative. OOS locked. See findings.md.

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

---

## Hypothesis 3 — NY Open AMD (Accumulation, Manipulation, Distribution)

**Hypothesis:** Price accumulates a range during premarket (06:00-09:30 ET),
manipulates one side of it in the first 30 minutes after NY open (09:30-10:00 ET),
then distributes toward the opposite extreme.

**Structural reason:** The NY open is the highest-volume transition of the day.
Algorithms raid obvious premarket highs/lows to harvest stops before the real
directional move. The manipulation leg is the tell — whoever got stopped out
funded the distribution leg.

**Entry:** First 5-min bar that closes back inside the premarket range after
the sweep, within the 09:30-10:00 ET window.

**Stop:** Beyond the sweep extreme + 2 ticks.

**Target:** Opposite side of the premarket range.

**Filters:**
- Premarket range defined as 06:00-09:30 ET high/low
- Sweep = price trades outside the range during 09:30-10:00 ET
- Reclaim = 5-min close back inside the range after the sweep
- Both sides valid (sweep high → short, sweep low → long)

**Status:** Step 1 complete. Awaiting backtest.

**IS window:** 2018-01-01 to 2023-12-31
**OOS window:** 2024-01-01 to 2026-08-06 (locked)
