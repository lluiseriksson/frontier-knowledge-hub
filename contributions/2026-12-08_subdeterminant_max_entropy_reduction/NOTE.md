# Maximizing absolute subdeterminants: reductions to maximum-entropy sampling and the linx relaxation (`arXiv:2612.10952`)

- **Cycle:** `#1931` | **Contrib:** `#18442` | **Sweep:** `#19938`
- **Opportunity ID:** `OPP-2026-12-08-19968`
- **Domain:** `Convex Combinatorial Optimization & Matrix Analysis (math.OC)`
- **Python Verifier (`-W error`):** [`verify_subdeterminant_max_entropy_reduction.py`](./verify_subdeterminant_max_entropy_reduction.py) — `CHECKS=76`, `OVERALL: ALL PASS`, `CERT_SHA256=9334bd0f280285807869e1b7bf43701f4ba1fdb98daf96d728854875b9d86d15`
- **Lean 4.36.0 Module:** [`lean/SubdeterminantMaxEntropyReduction.lean`](./lean/SubdeterminantMaxEntropyReduction.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Reduces max-|det A[S,T]| subdeterminant problems to maximum-entropy sampling via rank factorization log|det C[S,T]| = 1/2 ldet((FF^T)[S,S]) + 1/2 ldet((GG^T)[T,T]) and sparse reflexive inverses.

- Verified 76 exact-Q rank-factorization minor determinant identities, sparse reflexive generalized inverses (nnz <= r^2), and full P1..P4 Moore-Penrose equations
- Formalized 20 Init-only Lean 4.36.0 theorems proving 2x2 multiplicativity det2_multiplicative, Cauchy-Binet square positivity, and Penrose contractions (ALL_ZERO_BAD)
