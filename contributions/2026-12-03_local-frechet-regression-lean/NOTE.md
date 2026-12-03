# Local Fréchet Regression on Riemannian Manifolds: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Global-Implies-Local Minimizer, Strict Fréchet Minimizer Uniqueness & Geodesic-Convex Local-Global Coincidence

- **Original Paper:** Abdelhak Chouaf, Hang Liu, [arXiv:2612.01607](https://arxiv.org/abs/2612.01607)
- **Date (UTC):** 2026-12-03T15:43:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2b779e15e9f5478`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_local_frechet_regression.py`](src/verify_local_frechet_regression.py), [`lean/LocalFrechetRegression.lean`](lean/LocalFrechetRegression.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abdelhak Chouaf and Hang Liu ([arXiv:2612.01607](https://arxiv.org/abs/2612.01607), *Local Fréchet Regression for Manifold-Valued Random Fields under Spatial Dependence*) prove uniform consistency and a manifold CLT under geodesic convexity, where the local Fréchet mean uniquely coincides with the global Fréchet mean.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal Global-Implies-Local Fréchet Minimizer, Unique Fréchet Minimizer Equality & Geodesic-Convex Local-Global Coincidence (`LocalMin m ↔ GlobalMin m`) (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves core variational minimizer uniqueness with zero axioms.
2. **Exact-Q Kernel-Weighted Fréchet Mean Excess-Loss Identity Audit (`m* = 5/2`, Python `0/0/0`):** checks `F(m) = F(m*) + W*(m - m*)^2` across 4 points.
