# Sweep #25719 — Variance Reduction Note 8: The Convergence of SDCA (`arXiv:2612.09836`, Cycle #2818)

- **Date:** 2026-12-10
- **Paper:** *Variance Reduction Note 8: The Convergence of SDCA*, `arXiv:2612.09836` (`Convex Optimization & Dual Coordinate Methods, SDCA Convergence (math.OC)`)
- **Contribution:** [#23208 — `contributions/2026-12-10_sdca_variance_reduction_convergence/NOTE.md`](../contributions/2026-12-10_sdca_variance_reduction_convergence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25624` | **Verifier SHA-256:** `07efb40ded6ced6703adaf103c7d51653bbe59051c89054cd593ff4df0bb6851`
- **Verification:** **CLEAN PASS** — `python -W error verify_sdca_convergence.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SDCAConvergence.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering Fenchel-Young ridge duality gap and exact coordinate gain, geometric contraction & tail averaging, and KKT gradient match
- Formalized 20 Init-only Lean 4.36.0 theorems including fenchel_ridge_gap_identity, dual_step_quad_optimality, and kkt_residual_zero (ALL_ZERO_BAD)
