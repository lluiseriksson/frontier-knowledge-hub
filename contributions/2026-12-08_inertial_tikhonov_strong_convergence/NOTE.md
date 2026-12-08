# Strong Convergence without an Eventual Ball Condition: Inertial Tikhonov Dynamics and a Proximal-Gradient Algorithm (`arXiv:2612.10930`)

- **Cycle:** `#1942` | **Contrib:** `#18453` | **Sweep:** `#19949`
- **Opportunity ID:** `OPP-2026-12-08-19979`
- **Domain:** `Continuous & Proximal Convex Optimization (math.OC)`
- **Python Verifier (`-W error`):** [`verify_inertial_tikhonov_strong_convergence.py`](./verify_inertial_tikhonov_strong_convergence.py) — `CHECKS=76`, `OVERALL: ALL PASS`, `CERT_SHA256=a041db27d3f8b05500b44f6eea44648c1c3089cdb664209620bc60e2fb0f547c`
- **Lean 4.36.0 Module:** [`lean/InertialTikhonovStrongConvergence.lean`](./lean/InertialTikhonovStrongConvergence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves strong convergence to the minimum-norm solution P_S(0) across Tikhonov regimes q in [0,1), p <= q+1 and critical q=1, p < 2, alpha >= 3 without eventual ball assumptions.

- Verified 76 exact-Q regime admissibility sweeps, damped comparison Euler contractions (1 - eta*dt/t_k), and minimum-norm projection inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems covering regimeOne_p_lt_two, regimeTwo_damping_slack, and comparison_damping_factor (ALL_ZERO_BAD)
