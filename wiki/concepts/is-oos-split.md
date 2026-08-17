---
type: concept
updated: 2026-08-17
---

# In-Sample / Out-of-Sample Split

## Protocol (standard for this project)

| Period | Dates | Purpose |
|---|---|---|
| In-sample (IS) | 2018-01-01 to 2023-12-31 | Parameter selection and filter testing |
| Out-of-sample (OOS) | 2024-01-01 to 2026-08-06 | Final validation — run exactly once |

## Rules

1. **Split BEFORE testing.** Never look at OOS data while designing filters.
2. **OOS unlock gate:** Best IS combo must have n >= 100 trades AND EV > 0 after cost.
3. **OOS run exactly once.** No parameter adjustments after seeing OOS results.
4. **If OOS fails:** log in `Failed Ideas/ledger.md` and stop. Do not re-test on OOS.

## Rationale for 2018 IS Start

NQ data goes to 2010 but pre-2018 microstructure differs significantly (pre-HFT
proliferation era). Using 2018+ ensures IS is representative of current conditions.

## Sensitivity Sweep (required before OOS unlock)

Run ±25% on any key parameter (e.g., reclaim window). If EV swings > 30% from
baseline at the ±25% marks, call it a SPIKE (fragile, do not proceed). If within
30%, call it a PLATEAU (acceptable).

## Related

- [[rr-expectancy]]
- [[../experiments/asia-low-sweep-combo]] — first application of this protocol
