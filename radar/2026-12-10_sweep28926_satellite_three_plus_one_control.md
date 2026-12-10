# Sweep #28926 — One Wheel Is Enough: Control Strategies for the 3+1 Actuator Architecture Across Small Satellite Mission Profiles (`arXiv:2612.15492`, Cycle #3355)

- **Date:** 2026-12-10
- **Paper:** *One Wheel Is Enough: Control Strategies for the 3+1 Actuator Architecture Across Small Satellite Mission Profiles*, `arXiv:2612.15492` (`Systems and Control (eess.SY)`)
- **Contribution:** [#25940 — `contributions/2026-12-10_satellite_three_plus_one_control/NOTE.md`](../contributions/2026-12-10_satellite_three_plus_one_control/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28831` | **Verifier SHA-256:** `a8f6fdf80ca86da97261f6c27ad4bd372f51036b4aa34ea3dc4daa87a279a61a`
- **Verification:** **CLEAN PASS** — `python -W error verify_satellite_three_plus_one_control.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SatelliteThreePlusOneControl.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q spacecraft control suites confirming magnetorquer orthogonality, 3+1 3-axis determinant non-vanishing, and wheel momentum unloading
- Formalized 20 Init-only Lean 4.36.0 theorems including cross_orthogonality_zero, combined_authority_det_pos, and unloaded_momentum_conservation (ALL_ZERO_BAD)
