# One Wheel Is Enough: Control Strategies for the 3+1 Actuator Architecture Across Small Satellite Mission Profiles (`arXiv:2612.15492`)

- **Cycle:** `#3355` | **Contrib:** `#25940` | **Sweep:** `#28926`
- **Opportunity ID:** `OPP-2026-12-10-28831`
- **Domain:** `Systems and Control (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_satellite_three_plus_one_control.py`](./verify_satellite_three_plus_one_control.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a8f6fdf80ca86da97261f6c27ad4bd372f51036b4aa34ea3dc4daa87a279a61a`
- **Lean 4.36.0 Module:** [`SatelliteThreePlusOneControl.lean`](./SatelliteThreePlusOneControl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies pure magnetorquer orthogonality tau_m . B = 0 (eq:mtq_torque), 3+1 combined authority full-rank determinant det3 = B_z^2 = 1/4 != 0 when wheel axis a_w . B != 0 (eq:combined_torque_set), and discrete desaturation balance h1 = 3/20 < h0.

- Verified 3 exact-Q spacecraft control suites confirming magnetorquer orthogonality, 3+1 3-axis determinant non-vanishing, and wheel momentum unloading
- Formalized 20 Init-only Lean 4.36.0 theorems including cross_orthogonality_zero, combined_authority_det_pos, and unloaded_momentum_conservation (ALL_ZERO_BAD)
