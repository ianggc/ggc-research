---
type: concept
updated: 2026-08-17
---

# NQ Futures — Contract Specs and Sessions

## Contract Specs

| Field | Value |
|---|---|
| Full name | E-mini NASDAQ-100 Futures |
| Exchange | CME Globex |
| Tick size | 0.25 points |
| Tick value | $5.00 per contract |
| Point value | $20.00 per contract |
| 4 pts round-trip cost | 16 ticks = $80/contract |

## Session Windows (ET, DST-aware via `America/New_York`)

| Session | ET Hours | Notes |
|---|---|---|
| Asia | 18:00–00:00 | Prior calendar day 18h to midnight |
| London | 00:00–06:00 | High-liquidity overlap begins ~03:00 |
| NY AM | 06:00–12:00 | RTH open 09:30; highest liquidity |
| NY PM | 12:00–17:00 | Lower liquidity |

**UTC offset:** EST = UTC-5, EDT = UTC-4. Always use DST-aware conversion.

## Data Files Available

| File | Timeframe | Range |
|---|---|---|
| `Downloads/nq_30m.parquet` | 30 min | 2010-07-07 to 2026-08-06 |
| `Downloads/nq_5m.parquet` | 5 min | 2010-07-07 to 2026-08-06 |
| `Downloads/NQ_OHLCV_1S_2010_2026.parquet` | 1 second | 2010 to 2026 |

**Column format:** `ts` (UTC datetime), `open`, `high`, `low`, `close`, `volume`

## Python Environment

- **Analysis:** `C:/Users/carme/Downloads/eterna-underwriting-brain-main/eterna-underwriting-brain-main/.venv/Scripts/python.exe`
  (pandas 3.0.3, pyarrow 24.0.0)
- **Stdlib scripts:** `C:/Users/carme/AppData/Local/Python/pythoncore-3.14-64/python.exe`

## Related

- [[asia-session-sweep]]
- [[rr-expectancy]]
