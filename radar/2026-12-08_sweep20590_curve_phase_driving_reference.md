# Sweep #20590 — Online Learning of Driver-Preferred Lateral References for Personalized Automated Driving (`arXiv:2612.11451`, Cycle #2138)

- **Date:** 2026-12-08
- **Paper:** *Online Learning of Driver-Preferred Lateral References for Personalized Automated Driving*, `arXiv:2612.11451` (`Automated Driving Curve Phase & Lateral Dynamics (cs.RO, eess.SY)`)
- **Contribution:** [#18804 — `contributions/2026-12-08_curve_phase_driving_reference/NOTE.md`](../contributions/2026-12-08_curve_phase_driving_reference/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20620` | **Verifier SHA-256:** `f4b67a762ce7fc7f1c8197c0b8e6fe5856320d46452d77f822955dac936acb15`
- **Verification:** **CLEAN PASS** — `python -W error verify_curve_phase_driving_reference.py` -> `CHECKS=6`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CurvePhaseDrivingReference.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 6 exact-Q arc-length phase parameterizations and 4-state kinematic lateral transition steps
- Formalized 20 Init-only Lean 4.36.0 theorems including curveTheta_le_max, curveTheta_diff, and latStep_linear_u (ALL_ZERO_BAD)
