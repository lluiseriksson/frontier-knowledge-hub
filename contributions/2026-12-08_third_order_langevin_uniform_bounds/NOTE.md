# Quantitative Convergence and Uniform Error Bounds for Third-Order Langevin Samplers (`arXiv:2612.10950`)

- **Cycle:** `#1937` | **Contrib:** `#18448` | **Sweep:** `#19944`
- **Opportunity ID:** `OPP-2026-12-08-19974`
- **Domain:** `Numerical Analysis & Langevin MCMC (math.NA)`
- **Python Verifier (`-W error`):** [`verify_third_order_langevin_uniform_bounds.py`](./verify_third_order_langevin_uniform_bounds.py) — `CHECKS=255`, `OVERALL: ALL PASS`, `CERT_SHA256=37693b13e2223a4716edc4eb13b139bea0dcdbfdd67ca13af08a2411b81af3ea`
- **Lean 4.36.0 Module:** [`lean/ThirdOrderLangevinUniformBounds.lean`](./lean/ThirdOrderLangevinUniformBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves uniform-in-time Wasserstein convergence in the domain 4 <= gamma^2/xi <= xi via curvature interpolation J_1^T S_h J_1 <= (1-delta) S_h and geometric block transfer.

- Verified 255 exact-Q parameter-domain inequalities forcing xi >= 4 and gamma^2 >= 16, geometric block error series, and matrix contraction factors
- Formalized 20 Init-only Lean 4.36.0 theorems proving paramRegion_implies_xi_ge_four, paramRegion_implies_gam_sq_ge_16, and geometric decay (ALL_ZERO_BAD)
