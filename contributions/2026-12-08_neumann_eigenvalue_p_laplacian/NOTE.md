# Sharpness of a Lower Bound for the First Nonzero Neumann Eigenvalue of the p-Laplacian (`arXiv:2612.11469`)

- **Cycle:** `#1803` | **Contrib:** `#18314` | **Sweep:** `#19810`
- **Opportunity ID:** `OPP-2026-12-08-19840`
- **Domain:** `Spectral Geometry & Nonlinear PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_neumann_eigenvalue_p_laplacian.py`](./verify_neumann_eigenvalue_p_laplacian.py) — `CHECKS=43`, `OVERALL: ALL PASS`, `CERT_SHA256=16d3ff65d4c8e55bc08d311413f5e3e4c775172be7c1655f94574141b6d3f3e8`
- **Lean 4.36.0 Module:** [`lean/NeumannEigenvaluePLaplacian.lean`](./lean/NeumannEigenvaluePLaplacian.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Dirichlet-Neumann eigenvalue comparisons Lambda <= lambda^{DN}_p(C_beta) <= Lambda / cos^p(beta/2) on rhombic double cones and spectral sandwich j_{0,1}^2 < pi^2 < j_{1,1}^2.

- Verified exact rational cos(beta/2) Taylor lower envelopes, sector comparison inequalities across angles and exponents p >= 2, (n-1)/n monotonicity, and Bessel-pi eigenvalue gaps
- Formalized 20 Init-only Lean 4.36.0 theorems for Bessel-pi spectral ordering, cos Taylor lower bounds, and strict (n-1)/n dimension ratio monotonicity (ALL_ZERO_BAD)
