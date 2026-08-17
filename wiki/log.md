---
type: log
---

# Wiki Log

> Append-only. Never edit existing entries. One line per event.
> Format: `## [YYYY-MM-DD] <type> | <what happened> | <outcome>`
> Types: setup | experiment | concept | research | fix | note

---

## [2026-08-17] setup | Initialized LLM-maintained wiki for NQ futures trading research workspace | Complete — skeleton, SCHEMA, CLAUDE.md, hooks, Obsidian config all created

## [2026-08-17] experiment | Asia low sweep combo test: reclaim<=30m + London session + displacement vs single filters (IS 2018-2023, NQ 5m+30m, 4pt cost) | FAILED-IS — best combo (displacement) EV=-0.614; all combos negative expectancy; OOS locked

## [2026-08-17] experiment | Asia Reversal H1 mechanic test: decisions.md stop (sweep_low-0.5pts) + Asia high target, London+reclaim<=30min (IS 2018-2023, nq_5m_clean, 4pt cost) | FAILED-IS — n=476, hit=16.4%, avgR=-0.722, PF=0.98; sensitivity PLATEAU ±5%; OOS locked; H1 mechanic retired

## [2026-08-17] note | H2 hypothesis defined in decisions.md: fixed 10pt stop / 2R (20pt) target, London+reclaim<=30min — decouples RR from Asia range size; awaiting backtest | Pending

## [2026-08-17] note | H3 hypothesis defined in decisions.md: NY open AMD — premarket range 06:00-09:30 ET, manipulation 09:30-10:00 ET, both directions; awaiting backtest | Pending

## [2026-08-17] experiment | H3 NY open AMD IS backtest: premarket range sweep+reclaim, both directions, 30-min window (IS 2018-2023, nq_5m_clean, 4pt cost) | FAILED-IS — n=1171, hit=37.1%, avgR=-0.298; shorts better than longs; sensitivity PLATEAU; OOS locked

## [2026-08-17] experiment | H2 Asia reversal fixed stop/target: 3x3 grid stop=[7.5/10/12.5]pt x target=[15/20/25]pt, London+reclaim<=30min (IS 2018-2023, nq_5m_clean, 4pt cost) | FAILED-IS — all 9 combos negative; best avgR=-0.314 (stop=12.5/target=20); hit rate 23-44% never clears break-even; OOS locked
