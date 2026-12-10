# Delta-Plan: World-Model Planning Before the Next Frame via Differential Solution Tracking (`arXiv:2612.08946`)

- **Cycle:** `#3139` | **Contrib:** `#25029` | **Sweep:** `#27820`
- **Opportunity ID:** `OPP-2026-12-10-27725`
- **Domain:** `Robotics (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_delta_plan_tracking.py`](./verify_delta_plan_tracking.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=968bc064cdb9e9e1662f18d9b7860641eecaef1cb0d5308415fce3c3a55ca5d7`
- **Lean 4.36.0 Module:** [`DeltaPlanTracking.lean`](./DeltaPlanTracking.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact one-step Newton-KKT differential correction A^{corr} = A*(z + dz) eq:update-action, optimal unit Newton step tau* = 1 lem:approximate-tracking, and horizon shift preservation.

- Verified 3 exact-Q quadratic-MPC tracking suites confirming one-step KKT solution equality for perturbed state z + dz, exact tau*=1 step ratio, and horizon length conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including exact_one_step_tracking_cleared, optimal_newton_damping_unit, and spd_hessian_2x2_det_pos (ALL_ZERO_BAD)
