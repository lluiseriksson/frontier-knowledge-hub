# Disjoint minimal graphs with zero boundary values (`arXiv:2612.11276`)

- **Cycle:** `#1872` | **Contrib:** `#18383` | **Sweep:** `#19879`
- **Opportunity ID:** `OPP-2026-12-08-19909`
- **Domain:** `Minimal Surfaces & Geometric PDEs (math.DG)`
- **Python Verifier (`-W error`):** [`verify_disjoint_minimal_graphs_zero_boundary.py`](./verify_disjoint_minimal_graphs_zero_boundary.py) — `CHECKS=41`, `OVERALL: ALL PASS`, `CERT_SHA256=59a6ce7997e70a83fe1c22e4aefb38cc38c89b68de4218c3e0960d8f0e4ff53b`
- **Lean 4.36.0 Module:** [`lean/DisjointMinimalGraphsZeroBoundary.lean`](./lean/DisjointMinimalGraphsZeroBoundary.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves at most 2 disjoint positive minimal graph domains with zero boundary values on R^2 (at most 1 if sublinear), height-curvature u kappa <= nu, and convex Psi.

- Verified exact Q catenoid-slope Pythagorean identity 1 + |Du|^2 = nu^{-2}, u^2(-K_g)(1+|Du|^2) <= 1, convex potential midpoint bounds, and affine Rayleigh slope decay
- Formalized 20 Init-only Lean 4.36.0 theorems for domain cardinality caps (<= 2 and <= 1), conformal Pythagorean normals, and Rayleigh monotonicity (ALL_ZERO_BAD)
