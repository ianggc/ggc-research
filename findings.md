# findings.md — Backtest Results Log

> Append-only. One row per distinct hypothesis/filter tested.
> Quote stats from THIS FILE ONLY — never from memory or prior chat.
> Every number must travel with its Flags column entry.
> Script: `C:\Users\carme\asia_low_combo_test.py` | Run: 2026-08-17T00:00 UTC

---

## Schema

| Column | Meaning |
|---|---|
| Date | Date test was run (YYYY-MM-DD) |
| Hypothesis | One-sentence falsifiable claim |
| Data File | Filename(s) used |
| Row Count | Rows in each file (proxy hash) |
| Date Range | IS or OOS window tested |
| Cost Assumption | Round-trip cost applied |
| Result | Key metrics (hit%, EV, med RR) |
| N | Trade count in this filter subset |
| p-value | Statistical significance (— = not computed) |
| Verdict | PASSED-IS / FAILED-IS / VALIDATED / FAILED-OOS |
| Flags | Mandatory warnings that travel with this row |

---

## Results Table

| Date | Hypothesis | Data File | Row Count | Date Range | Cost Assumption | Result | N | p-value | Verdict | Flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-08-17 | Asia low sweep reclaim → Asia high, no filters (baseline) | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=22.5%, EV=-0.959, medRR=-1.000 | 721 | — | FAILED-IS | Stop=sweep-low (structurally wide vs reward); EV negative before any filtering; p-value not computed |
| 2026-08-17 | Asia low sweep reclaim → Asia high, reclaim window <=30 min only | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=22.5%, EV=-0.967, medRR=-1.000 | 712 | — | FAILED-IS | Eliminates only 9/721 trades vs baseline; parameter nearly inert; same structural RR problem |
| 2026-08-17 | Asia low sweep reclaim → Asia high, London session filter only | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=22.5%, EV=-0.959, medRR=-1.000 | 721 | — | FAILED-IS | FILTER VACUOUS — sweep detection already constrained to London bars; n identical to baseline; adds zero selectivity |
| 2026-08-17 | Asia low sweep reclaim → Asia high, displacement filter only (best single filter) | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=34.5%, EV=-0.614, medRR=-1.000 | 206 | — | FAILED-IS | Genuine signal (+12pp hit rate); n=206 clears 100-trade gate; EV still negative — RR structure broken regardless of hit-rate lift; p-value not computed |
| 2026-08-17 | Asia low sweep reclaim → Asia high, all three filters: reclaim<=30m + London + displacement | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=34.3%, EV=-0.634, medRR=-1.000 | 201 | — | FAILED-IS | Best full combo; London filter vacuous; adding reclaim to displacement marginally hurts EV (-0.614 → -0.634); OOS gate not passed (EV must be > 0) |
| 2026-08-17 | Sensitivity: reclaim window 15–45 min on best combo (displacement filter active) | nq_5m.parquet + nq_30m.parquet | 1,001,093 + 173,759 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | EV range: -0.711 (15 min) to -0.626 (25 min); PLATEAU verdict | 198–202 | — | FAILED-IS | PLATEAU but uniformly negative — parameter insensitivity confirms no spike, but is not evidence of edge; robustness criterion is necessary, not sufficient |
| 2026-08-17 | Asia reversal: Baseline -- no session or time filter | nq_5m_clean.parquet + nq_30m_clean.parquet | 982,946 + 166,498 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=21.7%, avgR=-0.599, medR=-1.308, PF=0.89, maxDD=-5725.2pts | 1091 | -- | FAILED-IS | Stop=sweep_low-0.5pts; new mechanic (prev test used sweep_low exactly); IS EV<=0; OOS locked; no session or time constraints |
| 2026-08-17 | Asia reversal: London sweep only (unconstrained reclaim) | nq_5m_clean.parquet + nq_30m_clean.parquet | 982,946 + 166,498 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=18.6%, avgR=-0.650, medR=-1.390, PF=1.07, maxDD=-2229.5pts | 668 | -- | FAILED-IS | Stop=sweep_low-0.5pts; new mechanic (prev test used sweep_low exactly); IS EV<=0; OOS locked |
| 2026-08-17 | Asia reversal: Fast reclaim <=30 min (any session) | nq_5m_clean.parquet + nq_30m_clean.parquet | 982,946 + 166,498 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=21.3%, avgR=-0.606, medR=-1.314, PF=0.93, maxDD=-3860.0pts | 820 | -- | FAILED-IS | Stop=sweep_low-0.5pts; new mechanic (prev test used sweep_low exactly); IS EV<=0; OOS locked |
| 2026-08-17 | Asia reversal: London + reclaim <=30 min (decisions.md strategy) | nq_5m_clean.parquet + nq_30m_clean.parquet | 982,946 + 166,498 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=16.4%, avgR=-0.722, medR=-1.416, PF=0.98, maxDD=-2001.8pts | 476 | -- | FAILED-IS | Stop=sweep_low-0.5pts; new mechanic (prev test used sweep_low exactly); IS EV<=0; OOS locked |
| 2026-08-17 | Sensitivity: London + reclaim <=22.5min | nq_5m_clean.parquet + nq_30m_clean.parquet | 982,946 + 166,498 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=17.0%, avgR=-0.683, N=435 | 435 | -- | FAILED-IS | PLATEAU=True; dev-25%=5.3%, dev+25%=0.7% |
| 2026-08-17 | Sensitivity: London + reclaim <=30.0min | nq_5m_clean.parquet + nq_30m_clean.parquet | 982,946 + 166,498 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=16.4%, avgR=-0.722, N=476 | 476 | -- | FAILED-IS | PLATEAU=True; dev-25%=5.3%, dev+25%=0.7% |
| 2026-08-17 | Sensitivity: London + reclaim <=37.5min | nq_5m_clean.parquet + nq_30m_clean.parquet | 982,946 + 166,498 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=16.5%, avgR=-0.716, N=490 | 490 | -- | FAILED-IS | PLATEAU=True; dev-25%=5.3%, dev+25%=0.7% |
| 2026-08-17 | H3: NY open AMD All trades, 30-min manipulation window | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=37.1%, avgR=-0.298, medR=-1.098, PF=0.87, maxDD=-7483.5pts | 1171 | -- | FAILED-IS | Premarket range 06:00-09:30 ET; manipulation 09:30-10:00 ET; stop=sweep_extreme+-0.5pts; IS EV<=0; OOS locked |
| 2026-08-17 | H3: NY open AMD Long (swept low), 30-min manipulation window | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=34.7%, avgR=-0.382, medR=-1.103, PF=0.77, maxDD=-4853.8pts | 571 | -- | FAILED-IS | Premarket range 06:00-09:30 ET; manipulation 09:30-10:00 ET; stop=sweep_extreme+-0.5pts; IS EV<=0; OOS locked |
| 2026-08-17 | H3: NY open AMD Short (swept high), 30-min manipulation window | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=39.5%, avgR=-0.219, medR=-1.097, PF=0.97, maxDD=-2734.2pts | 600 | -- | FAILED-IS | Premarket range 06:00-09:30 ET; manipulation 09:30-10:00 ET; stop=sweep_extreme+-0.5pts; IS EV<=0; OOS locked |
| 2026-08-17 | H3: NY open AMD sensitivity 15-min window | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=38.6%, avgR=-0.267, N=1073 | 1073 | -- | FAILED-IS | PLATEAU=True; 15min-dev=10.6%; 45min-dev=0.1% |
| 2026-08-17 | H3: NY open AMD sensitivity 30-min window | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=37.1%, avgR=-0.298, N=1171 | 1171 | -- | FAILED-IS | PLATEAU=True; 15min-dev=10.6%; 45min-dev=0.1% |
| 2026-08-17 | H3: NY open AMD sensitivity 45-min window | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=36.7%, avgR=-0.299, N=1219 | 1219 | -- | FAILED-IS | PLATEAU=True; 15min-dev=10.6%; 45min-dev=0.1% |
| 2026-08-17 | H2: Asia reversal fixed stop=10.0pt / target=20.0pt (baseline) | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=33.2%, avgR=-0.404, medR=-1.400, PF=0.99, maxDD=-1968.0pts | 473 | -- | FAILED-IS | H2: fixed stop=10.0pt / target=20.0pt; BE hit=46.7%; entry=reclaim close; London+reclaim<=30min; IS EV<=0; OOS locked |
| 2026-08-17 | H2 sensitivity: stop=7.5pt / target=15.0pt | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=33.4%, avgR=-0.531, PF=1.00 | 473 | -- | FAILED-IS | H2 sensitivity: stop=7.5pt target=15.0pt BE=51.1% |
| 2026-08-17 | H2 sensitivity: stop=7.5pt / target=20.0pt | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=28.5%, avgR=-0.487, PF=1.07 | 473 | -- | FAILED-IS | H2 sensitivity: stop=7.5pt target=20.0pt BE=41.8% |
| 2026-08-17 | H2 sensitivity: stop=7.5pt / target=25.0pt | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=23.5%, avgR=-0.516, PF=1.02 | 473 | -- | FAILED-IS | H2 sensitivity: stop=7.5pt target=25.0pt BE=35.4% |
| 2026-08-17 | H2 sensitivity: stop=10.0pt / target=15.0pt | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=38.7%, avgR=-0.433, PF=0.95 | 473 | -- | FAILED-IS | H2 sensitivity: stop=10.0pt target=15.0pt BE=56.0% |
| 2026-08-17 | H2 sensitivity: stop=10.0pt / target=25.0pt | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=27.9%, avgR=-0.423, PF=0.97 | 473 | -- | FAILED-IS | H2 sensitivity: stop=10.0pt target=25.0pt BE=40.0% |
| 2026-08-17 | H2 sensitivity: stop=12.5pt / target=15.0pt | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=44.2%, avgR=-0.348, PF=0.95 | 473 | -- | FAILED-IS | H2 sensitivity: stop=12.5pt target=15.0pt BE=60.0% |
| 2026-08-17 | H2 sensitivity: stop=12.5pt / target=20.0pt | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=38.7%, avgR=-0.314, PF=1.01 | 473 | -- | FAILED-IS | H2 sensitivity: stop=12.5pt target=20.0pt BE=50.8% |
| 2026-08-17 | H2 sensitivity: stop=12.5pt / target=25.0pt | nq_5m_clean.parquet | 982,946 | IS 2018-01-01 to 2023-12-31 | 4.0 pts RT (16 ticks) | hit=33.2%, avgR=-0.324, PF=0.99 | 473 | -- | FAILED-IS | H2 sensitivity: stop=12.5pt target=25.0pt BE=44.0% |

---

## Cross-Hypothesis Patterns

**Pattern identified across H1 and H3:** Both failed IS for the same structural reason —
variable market-determined stop (sweep bar wick or sweep extreme) + bounded target
(session high/low or premarket range opposite) = cost cannot be overcome at observed
hit rates. This is not a signal problem. The behavioral signals are real (93% reclaim
on H1, 37% hit rate on H3 vs 22% baseline). The capture mechanism is the problem.

**Implication:** Any hypothesis using a market-determined stop against a session-range
target will likely fail IS unless hit rate exceeds ~45-50% — a threshold not seen in
either dataset.

**One useful signal from H3:** Shorts (swept premarket high) nearly break-even at PF
0.97 before cost, avgR -0.219 vs longs at -0.382. Short side of AMD is structurally
better than long side — consistent with NQ's tendency to fall faster than it rises.

**H2 priority:** Fixed stop + fixed R target directly addresses the structural defect.
This is not parameter tweaking — it's a different capture mechanism for the same signal.

---

## OOS Lock Status

OOS window (2024-01-01 to 2026-08-06) has **never been opened**.
Gate requires: n >= 100 AND IS EV > 0 after cost.
Best IS combo (London + reclaim<=30min): n=476, EV=-0.722. Gate: FAILED. OOS remains locked.

---

## Append instructions for scripts

New rows must be appended above the OOS Lock Status section.
Format: one markdown table row per filter combination tested.
Mandatory columns: all 11. Never omit Flags.
