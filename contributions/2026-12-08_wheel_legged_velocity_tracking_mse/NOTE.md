# C3-LoRM: Unified Multi-Skill Locomotion Control for Wheel-Legged Robots via Contrastive Command-Conditioned Low-Rank Modulation (`arXiv:2612.11178`)

- **Cycle:** `#2254` | **Contrib:** `#19190` | **Sweep:** `#21151`
- **Opportunity ID:** `OPP-2026-12-08-21181`
- **Domain:** `Wheel-Legged Locomotion Control & C3-LoRM Tracking (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_wheel_legged_velocity_tracking_mse.py`](./verify_wheel_legged_velocity_tracking_mse.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e74803eeb6e72637353c7ee773b53b97f7e1dc2fe4c1b2ef3e0fa91891880bfb`
- **Lean 4.36.0 Module:** [`lean/WheelLeggedVelocityTrackingMse.lean`](./lean/WheelLeggedVelocityTrackingMse.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies planar velocity tracking MSE bias-variance identity E_v = ||v_bar - v_cmd||^2 + Var(v), scale quadratic homogeneity, and 2x triangle bound.

- Verified 3 exact-Q velocity command trajectories confirming bias-variance orthogonal tracking decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including sum_sq_bound_2, trackErr2_triangle, and trackErr2_scale (ALL_ZERO_BAD)
