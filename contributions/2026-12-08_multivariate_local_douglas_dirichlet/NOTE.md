# Multivariate Local Douglas Formula on Superharmonically Weighted Dirichlet Spaces (`arXiv:2612.11703`)

- **Cycle:** `#1748` | **Contrib:** `#17919` | **Sweep:** `#19310`
- **Opportunity ID:** `OPP-2026-12-08-19340`
- **Domain:** `Complex Analysis & Operator Theory (math.CV, math.FA)`
- **Python Verifier (`-W error`):** [`verify_multivariate_local_douglas_dirichlet.py`](./verify_multivariate_local_douglas_dirichlet.py) — `CHECKS=22`, `OVERALL: ALL PASS`, `CERT_SHA256=cf95664327af8845519d74090920e5d9078baa2b93b79fd7f2fa5713b20c8208`
- **Lean 4.36.0 Module:** [`lean/MultivariateLocalDouglasDirichlet.lean`](./lean/MultivariateLocalDouglasDirichlet.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Extends local Douglas integrals to superharmonically weighted Dirichlet spaces on B^d, proving normal Poisson limit 2/||zeta-eta||^{2d} and joint complete hyperexpansivity / boundary 2-isometry.

- Verified exact Pythagorean unit-sphere coordinates in d=2,3, monotone dyadic convergence P(r*zeta, eta)/(1-r) -> 2/||zeta - eta||^{2d}, and symmetric Green-kernel quotient Phi(z,w) > 0
- Checked alternating forward-difference signs (Delta^1 >= 0, Delta^2 <= 0, Delta^3 >= 0) for interior weights vs exact Delta^2 = 0 for boundary 2-isometric multiplication tuples (supp(mu) subset dB^d)
- Formalized 20 Init-only Lean 4.36.0 theorems covering sphere norm identities, Poisson numerator positivity, Green symmetry, and vanishing second differences on affine norm sequences (ALL_ZERO_BAD)
