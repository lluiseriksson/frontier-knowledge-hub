# Online Learning of Driver-Preferred Lateral References for Personalized Automated Driving (`arXiv:2612.11451`)

- **Cycle:** `#2138` | **Contrib:** `#18804` | **Sweep:** `#20590`
- **Opportunity ID:** `OPP-2026-12-08-20620`
- **Domain:** `Automated Driving Curve Phase & Lateral Dynamics (cs.RO, eess.SY)`
- **Python Verifier (`-W error`):** [`verify_curve_phase_driving_reference.py`](./verify_curve_phase_driving_reference.py) — `CHECKS=6`, `OVERALL: ALL PASS`, `CERT_SHA256=f4b67a762ce7fc7f1c8197c0b8e6fe5856320d46452d77f822955dac936acb15`
- **Lean 4.36.0 Module:** [`lean/CurvePhaseDrivingReference.lean`](./lean/CurvePhaseDrivingReference.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies normalized curve-phase bounds tau_c(s) in [0, 1] and monotone lateral discrete-time affine state transitions.

- Verified 6 exact-Q arc-length phase parameterizations and 4-state kinematic lateral transition steps
- Formalized 20 Init-only Lean 4.36.0 theorems including curveTheta_le_max, curveTheta_diff, and latStep_linear_u (ALL_ZERO_BAD)
