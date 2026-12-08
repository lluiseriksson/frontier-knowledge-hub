# Sweep #19825 — Computing Invariant Subspaces of Skew-Symmetric Matrices with Riemannian Optimization (`arXiv:2612.11446`, Cycle #1818)

- **Date:** 2026-12-08
- **Paper:** *Computing Invariant Subspaces of Skew-Symmetric Matrices with Riemannian Optimization*, `arXiv:2612.11446` (`Numerical Optimization & Stiefel Manifolds (math.OC, math.NA)`)
- **Contribution:** [#18329 — `contributions/2026-12-08_skew_symmetric_riemannian_subspaces/NOTE.md`](../contributions/2026-12-08_skew_symmetric_riemannian_subspaces/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19855` | **Verifier SHA-256:** `0bdc16611b2e2b30e7cc6ea5e75434e61d14f47050543bc0bce5422c1a1b3f7c`
- **Verification:** **CLEAN PASS** — `python -W error verify_skew_symmetric_riemannian_subspaces.py` -> `CHECKS=26`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SkewSymmetricRiemannianSubspaces.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Givens-orthogonal RSD Omega = Q(J_2 tensor Sigma)Q^T, exact rank-2 Frobenius residual 2 s_2^2, and vanishing symmetric tangent projection sym(V^T grad) = 0
- Formalized 20 Init-only Lean 4.36.0 theorems for Stiefel rank bounds r <= floor(n/2), Pythagorean Givens orthogonality, and Frobenius residual nonnegativity (ALL_ZERO_BAD)
