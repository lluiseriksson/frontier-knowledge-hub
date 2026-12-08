# Complete Basis Canonicalization of Laplacian Eigenspaces with Moment n-Tuples (`arXiv:2612.11247`)

- **Cycle:** `#1887` | **Contrib:** `#18398` | **Sweep:** `#19894`
- **Opportunity ID:** `OPP-2026-12-08-19924`
- **Domain:** `Geometric Deep Learning & Lie Equivariance (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_laplacian_moment_canonicalization.py`](./verify_laplacian_moment_canonicalization.py) — `CHECKS=36`, `OVERALL: ALL PASS`, `CERT_SHA256=a23fae50adb19543546cc99880ede54d17fefad62c9e81e174de91dc7fee99ca`
- **Lean 4.36.0 Module:** [`lean/LaplacianMomentCanonicalization.lean`](./lean/LaplacianMomentCanonicalization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes rotation-equivariant moment n-tuples via Lie system A Lambda_k = G_k A, achieving exact completeness rank(X(U)) = dim Fix(H_U) and explaining distance-regular obstructions.

- Verified exact Q Gram orbit factorization U'=UQ, infinitesimal rotational moment derivatives up to degree 5, commutator equivariance [A,G]=0, and Fix(g) invariance
- Formalized 20 Init-only Lean 4.36.0 theorems for total-degree invariance in moment derivatives, parity signs, rank_Fix bounds, and so(d)+Sym(d) dimension splitting (ALL_ZERO_BAD)
