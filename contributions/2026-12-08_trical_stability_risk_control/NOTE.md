# TriCal: Joint Risk-Controlled Calibration of Sampling and Prediction Sets for Open-Ended Language Generation (`arXiv:2612.11321`)

- **Cycle:** `#2181` | **Contrib:** `#18847` | **Sweep:** `#20633`
- **Opportunity ID:** `OPP-2026-12-08-20663`
- **Domain:** `Conformal Risk Control & Open-Ended Language Generation (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_trical_stability_risk_control.py`](./verify_trical_stability_risk_control.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9b4ac2840c6c11dc768dd6332209342bf616aac9fc8775ae40c9688782e5bc92`
- **Lean 4.36.0 Module:** [`lean/TricalStabilityRiskControl.lean`](./lean/TricalStabilityRiskControl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies smooth conformal cluster penalty bounds S_M(c) in [0, 1] and joint sampling-set cost monotonicity J_beta(M, tau) >= M.

- Verified 3 exact-Q conformal cluster score evaluations and joint sampling-cost lower guarantees
- Formalized 20 Init-only Lean 4.36.0 theorems including jointCost_ge_m, smoothNum_anti_posSum, and looGap_shift (ALL_ZERO_BAD)
