# Sweep #28875 — EventFM: Zero-Shot Forecasting of What Happens When (`arXiv:2612.08454`, Cycle #3304)

- **Date:** 2026-12-10
- **Paper:** *EventFM: Zero-Shot Forecasting of What Happens When*, `arXiv:2612.08454` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25889 — `contributions/2026-12-10_eventfm_structural_point/NOTE.md`](../contributions/2026-12-10_eventfm_structural_point/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28780` | **Verifier SHA-256:** `3214988113d9f7174e02ab18d0608c76c1341df40049c96d23afcee159e21f14`
- **Verification:** **CLEAN PASS** — `python -W error verify_eventfm_structural_point.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EventfmStructuralPoint.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q point-process suites confirming subcritical Hawkes fixed-point solve, quantile monotonicity, and normalized joint event probabilities
- Formalized 20 Init-only Lean 4.36.0 theorems including inter_event_telescope, quantile_decoder_monotone, and joint_type_probability_sum (ALL_ZERO_BAD)
