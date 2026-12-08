# Spinning Sidewinding: Gravity-Assisted Rolling for Rapid Snake Robot Locomotion (`arXiv:2612.11540`)

- **Cycle:** `#2045` | **Contrib:** `#18556` | **Sweep:** `#20052`
- **Opportunity ID:** `OPP-2026-12-08-20082`
- **Domain:** `Bio-Inspired Locomotion & Quadrature Kinematics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_snake_robot_sidewinding_phase.py`](./verify_snake_robot_sidewinding_phase.py) — `CHECKS=29`, `OVERALL: ALL PASS`, `CERT_SHA256=d4ed033745e2dec3f85f7b588081c701910e27c5d013ffa0cd9cd82b0906f46d`
- **Lean 4.36.0 Module:** [`lean/SnakeRobotSidewindingPhase.lean`](./lean/SnakeRobotSidewindingPhase.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies elliptic quadrature rolling conservation (alpha_y/A_y)^2 + (alpha_p/A_p)^2 = 1 and discrete rotational-orbit wave orthogonality.

- Verified 29 exact-Q Pythagorean unit-circle rolling gaits, curvature bounds, and 4-orbit sin*cos quadrature cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including rolling_circle_amp_diag, orbit_cos_sum_zero, and orbit_quad_dot_zero (ALL_ZERO_BAD)
