# Sweep #19862 — Optimal integrability of m-subharmonic functions and complex Hessian equations (`arXiv:2612.11316`, Cycle #1855)

- **Date:** 2026-12-08
- **Paper:** *Optimal integrability of m-subharmonic functions and complex Hessian equations*, `arXiv:2612.11316` (`Several Complex Variables & Potential Theory (math.CV)`)
- **Contribution:** [#18366 — `contributions/2026-12-08_optimal_integrability_complex_hessian/NOTE.md`](../contributions/2026-12-08_optimal_integrability_complex_hessian/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19892` | **Verifier SHA-256:** `f214157e1a1e4e6a7d633eb6bc5e2bc460c409ef66ec74fe82ff6295b31827e4`
- **Verification:** **CLEAN PASS** — `python -W error verify_optimal_integrability_complex_hessian.py` -> `CHECKS=52`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OptimalIntegrabilityComplexHessian.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q conjugate exponent identity (n-m)/n + m/n = 1, homogeneous m-Hessian scaling sigma_m(lam E) = lam^m sigma_m(E), and Maclaurin cone inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems for complex Hessian critical exponent bounds, 2D Maclaurin inequality, and L^infty oscillation brackets (ALL_ZERO_BAD)
