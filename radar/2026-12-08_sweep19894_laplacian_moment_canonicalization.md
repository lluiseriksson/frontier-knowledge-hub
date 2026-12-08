# Sweep #19894 — Complete Basis Canonicalization of Laplacian Eigenspaces with Moment n-Tuples (`arXiv:2612.11247`, Cycle #1887)

- **Date:** 2026-12-08
- **Paper:** *Complete Basis Canonicalization of Laplacian Eigenspaces with Moment n-Tuples*, `arXiv:2612.11247` (`Geometric Deep Learning & Lie Equivariance (cs.LG)`)
- **Contribution:** [#18398 — `contributions/2026-12-08_laplacian_moment_canonicalization/NOTE.md`](../contributions/2026-12-08_laplacian_moment_canonicalization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19924` | **Verifier SHA-256:** `a23fae50adb19543546cc99880ede54d17fefad62c9e81e174de91dc7fee99ca`
- **Verification:** **CLEAN PASS** — `python -W error verify_laplacian_moment_canonicalization.py` -> `CHECKS=36`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LaplacianMomentCanonicalization.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Gram orbit factorization U'=UQ, infinitesimal rotational moment derivatives up to degree 5, commutator equivariance [A,G]=0, and Fix(g) invariance
- Formalized 20 Init-only Lean 4.36.0 theorems for total-degree invariance in moment derivatives, parity signs, rank_Fix bounds, and so(d)+Sym(d) dimension splitting (ALL_ZERO_BAD)
