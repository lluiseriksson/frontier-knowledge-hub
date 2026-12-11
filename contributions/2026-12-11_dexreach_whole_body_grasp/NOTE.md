# DexReach: GPU-Accelerated, Task-Driven Whole-Body Grasp and Contact-Aware Motion Generation with Online Safety Filtering (`arXiv:2612.17331`)

- **Cycle:** `#3461` | **Contrib:** `#27216` | **Sweep:** `#30367`
- **Opportunity ID:** `OPP-2026-12-11-30272`
- **Domain:** `Robotics (cs.RO); Systems and Control (eess.SY); Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_dexreach_whole_body_grasp.py`](./verify_dexreach_whole_body_grasp.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fe087394fbcce65a64ab746931942368cbf469ad8732f29da269889ed598212d`
- **Lean 4.36.0 Module:** [`DexreachWholeBodyGrasp.lean`](./DexreachWholeBodyGrasp.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies polyhedral task-wrench certificate A_w alpha = lambda w with joint torque limits (eq:capacity/eq:torque), Augmented Lagrangian exact feasibility collapse to J(z) = 1/10 (eq:al), and CAMP 99.2% vs 87.5%, HOPE 88% vs 56%, & RTX/Orin closed-loop timing margins.

- Verified 3 exact-Q whole-body grasp suites confirming wrench-cone LP feasibility, Augmented Lagrangian exact feasibility collapse, and O(T n_b^3) Gauss-Newton benchmarks
- Formalized 20 Init-only Lean 4.36.0 theorems including torque_bounds_nonneg_margins, augmented_lagrangian_exact_feasible, and banded_gn_work_pos (ALL_ZERO_BAD)
