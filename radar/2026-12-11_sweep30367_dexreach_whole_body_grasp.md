# Sweep #30367 — DexReach: GPU-Accelerated, Task-Driven Whole-Body Grasp and Contact-Aware Motion Generation with Online Safety Filtering (`arXiv:2612.17331`, Cycle #3461)

- **Date:** 2026-12-11
- **Paper:** *DexReach: GPU-Accelerated, Task-Driven Whole-Body Grasp and Contact-Aware Motion Generation with Online Safety Filtering*, `arXiv:2612.17331` (`Robotics (cs.RO); Systems and Control (eess.SY); Optimization and Control (math.OC)`)
- **Contribution:** [#27216 — `contributions/2026-12-11_dexreach_whole_body_grasp/NOTE.md`](../contributions/2026-12-11_dexreach_whole_body_grasp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30272` | **Verifier SHA-256:** `fe087394fbcce65a64ab746931942368cbf469ad8732f29da269889ed598212d`
- **Verification:** **CLEAN PASS** — `python -W error verify_dexreach_whole_body_grasp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DexreachWholeBodyGrasp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q whole-body grasp suites confirming wrench-cone LP feasibility, Augmented Lagrangian exact feasibility collapse, and O(T n_b^3) Gauss-Newton benchmarks
- Formalized 20 Init-only Lean 4.36.0 theorems including torque_bounds_nonneg_margins, augmented_lagrangian_exact_feasible, and banded_gn_work_pos (ALL_ZERO_BAD)
