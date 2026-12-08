# Sweep #19257 — Kronecker Closure of Cyclic Border-Regular & Triangular Matrix Families (`arXiv:2612.11175`, Cycle #1695)

- **Date:** 2026-12-08
- **Paper:** *A Kronecker-product construction of matrices with border-regularity and triangular properties*, `arXiv:2612.11175` (`Linear Algebra, Finite Fields & Number Theory (math.NT, math.CO)`)
- **Contribution:** [#17866 — `contributions/2026-12-08_kronecker_border_regular_matrices/NOTE.md`](../contributions/2026-12-08_kronecker_border_regular_matrices/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19287` | **Lemma ID:** `LEM-2026-12-08-333317054`
- **Verification:** **CLEAN PASS** — python -W error verify_kronecker_border_regular_matrices.py -> CHECKS=34/34, OVERALL: ALL PASS; lean -DwarningAsError=true KroneckerBorderRegularMatrices.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `873ad65be515276fd52e45d9e48adaebb4b0a7d4a2895e2dd3d6bbca83344400`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Bareiss & F_p minor verification of all cyclic top-anchored & left-anchored submatrices up to 8x8 binary Pascal H^{otimes 3}, U^{otimes 3}, H kron P_3, and P_p (p=2,3,5)
Confirmed compatibility split: H^{otimes l} satisfies both cyclic properties and upper-antidiagonal-triangularity while U^{otimes l} is top-cyclic and upper-triangular but fails left-cyclic
Formalized Kronecker block upper-triangularity, antidiagonal index bounds, Lucas-binomial zeros, and 2x2 base determinants across 20 Lean 4.36.0 theorems
