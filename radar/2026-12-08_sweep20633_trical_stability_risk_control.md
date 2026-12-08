# Sweep #20633 — TriCal: Joint Risk-Controlled Calibration of Sampling and Prediction Sets for Open-Ended Language Generation (`arXiv:2612.11321`, Cycle #2181)

- **Date:** 2026-12-08
- **Paper:** *TriCal: Joint Risk-Controlled Calibration of Sampling and Prediction Sets for Open-Ended Language Generation*, `arXiv:2612.11321` (`Conformal Risk Control & Open-Ended Language Generation (cs.AI)`)
- **Contribution:** [#18847 — `contributions/2026-12-08_trical_stability_risk_control/NOTE.md`](../contributions/2026-12-08_trical_stability_risk_control/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20663` | **Verifier SHA-256:** `9b4ac2840c6c11dc768dd6332209342bf616aac9fc8775ae40c9688782e5bc92`
- **Verification:** **CLEAN PASS** — `python -W error verify_trical_stability_risk_control.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TricalStabilityRiskControl.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q conformal cluster score evaluations and joint sampling-cost lower guarantees
- Formalized 20 Init-only Lean 4.36.0 theorems including jointCost_ge_m, smoothNum_anti_posSum, and looGap_shift (ALL_ZERO_BAD)
