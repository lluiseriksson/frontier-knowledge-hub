# Computing Invariant Subspaces of Skew-Symmetric Matrices with Riemannian Optimization (`arXiv:2612.11446`)

- **Cycle:** `#1818` | **Contrib:** `#18329` | **Sweep:** `#19825`
- **Opportunity ID:** `OPP-2026-12-08-19855`
- **Domain:** `Numerical Optimization & Stiefel Manifolds (math.OC, math.NA)`
- **Python Verifier (`-W error`):** [`verify_skew_symmetric_riemannian_subspaces.py`](./verify_skew_symmetric_riemannian_subspaces.py) — `CHECKS=26`, `OVERALL: ALL PASS`, `CERT_SHA256=0bdc16611b2e2b30e7cc6ea5e75434e61d14f47050543bc0bce5422c1a1b3f7c`
- **Lean 4.36.0 Module:** [`lean/SkewSymmetricRiemannianSubspaces.lean`](./lean/SkewSymmetricRiemannianSubspaces.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Derives Real Spectral Decomposition Eckart-Young rank-2r approximations and horizontal Stiefel gradients -Omega V J + V sym(Omega_par J) over St(n,2r)/OSp.

- Verified exact Q Givens-orthogonal RSD Omega = Q(J_2 tensor Sigma)Q^T, exact rank-2 Frobenius residual 2 s_2^2, and vanishing symmetric tangent projection sym(V^T grad) = 0
- Formalized 20 Init-only Lean 4.36.0 theorems for Stiefel rank bounds r <= floor(n/2), Pythagorean Givens orthogonality, and Frobenius residual nonnegativity (ALL_ZERO_BAD)
