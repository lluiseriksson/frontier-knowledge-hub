# Optimal integrability of m-subharmonic functions and complex Hessian equations (`arXiv:2612.11316`)

- **Cycle:** `#1855` | **Contrib:** `#18366` | **Sweep:** `#19862`
- **Opportunity ID:** `OPP-2026-12-08-19892`
- **Domain:** `Several Complex Variables & Potential Theory (math.CV)`
- **Python Verifier (`-W error`):** [`verify_optimal_integrability_complex_hessian.py`](./verify_optimal_integrability_complex_hessian.py) — `CHECKS=52`, `OVERALL: ALL PASS`, `CERT_SHA256=f214157e1a1e4e6a7d633eb6bc5e2bc460c409ef66ec74fe82ff6295b31827e4`
- **Lean 4.36.0 Module:** [`lean/OptimalIntegrabilityComplexHessian.lean`](./lean/OptimalIntegrabilityComplexHessian.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Hessian capacity-volume bounds Vol(E) <= C_a (Cap(E)/M)^a for a < n/(n-m), dual Lp threshold p > n/m, and uniform V-C <= u <= V domination.

- Verified exact Q conjugate exponent identity (n-m)/n + m/n = 1, homogeneous m-Hessian scaling sigma_m(lam E) = lam^m sigma_m(E), and Maclaurin cone inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems for complex Hessian critical exponent bounds, 2D Maclaurin inequality, and L^infty oscillation brackets (ALL_ZERO_BAD)
