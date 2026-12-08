# Sweep #19944 — Quantitative Convergence and Uniform Error Bounds for Third-Order Langevin Samplers (`arXiv:2612.10950`, Cycle #1937)

- **Date:** 2026-12-08
- **Paper:** *Quantitative Convergence and Uniform Error Bounds for Third-Order Langevin Samplers*, `arXiv:2612.10950` (`Numerical Analysis & Langevin MCMC (math.NA)`)
- **Contribution:** [#18448 — `contributions/2026-12-08_third_order_langevin_uniform_bounds/NOTE.md`](../contributions/2026-12-08_third_order_langevin_uniform_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19974` | **Verifier SHA-256:** `37693b13e2223a4716edc4eb13b139bea0dcdbfdd67ca13af08a2411b81af3ea`
- **Verification:** **CLEAN PASS** — `python -W error verify_third_order_langevin_uniform_bounds.py` -> `CHECKS=255`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ThirdOrderLangevinUniformBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 255 exact-Q parameter-domain inequalities forcing xi >= 4 and gamma^2 >= 16, geometric block error series, and matrix contraction factors
- Formalized 20 Init-only Lean 4.36.0 theorems proving paramRegion_implies_xi_ge_four, paramRegion_implies_gam_sq_ge_16, and geometric decay (ALL_ZERO_BAD)
