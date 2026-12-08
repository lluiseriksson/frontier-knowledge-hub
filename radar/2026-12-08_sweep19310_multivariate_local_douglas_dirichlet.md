# Sweep #19310 — Multivariate Local Douglas Formula on Superharmonically Weighted Dirichlet Spaces (`arXiv:2612.11703`, Cycle #1748)

- **Date:** 2026-12-08
- **Paper:** *Multivariate Local Douglas Formula on Superharmonically Weighted Dirichlet Spaces*, `arXiv:2612.11703` (`Complex Analysis & Operator Theory (math.CV, math.FA)`)
- **Contribution:** [#17919 — `contributions/2026-12-08_multivariate_local_douglas_dirichlet/NOTE.md`](../contributions/2026-12-08_multivariate_local_douglas_dirichlet/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19340` | **Verifier SHA-256:** `cf95664327af8845519d74090920e5d9078baa2b93b79fd7f2fa5713b20c8208`
- **Verification:** **CLEAN PASS** — `python -W error verify_multivariate_local_douglas_dirichlet.py` -> `CHECKS=22`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultivariateLocalDouglasDirichlet.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Pythagorean unit-sphere coordinates in d=2,3, monotone dyadic convergence P(r*zeta, eta)/(1-r) -> 2/||zeta - eta||^{2d}, and symmetric Green-kernel quotient Phi(z,w) > 0
- Checked alternating forward-difference signs (Delta^1 >= 0, Delta^2 <= 0, Delta^3 >= 0) for interior weights vs exact Delta^2 = 0 for boundary 2-isometric multiplication tuples (supp(mu) subset dB^d)
- Formalized 20 Init-only Lean 4.36.0 theorems covering sphere norm identities, Poisson numerator positivity, Green symmetry, and vanishing second differences on affine norm sequences (ALL_ZERO_BAD)
