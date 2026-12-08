# Sweep #19938 — Maximizing absolute subdeterminants: reductions to maximum-entropy sampling and the linx relaxation (`arXiv:2612.10952`, Cycle #1931)

- **Date:** 2026-12-08
- **Paper:** *Maximizing absolute subdeterminants: reductions to maximum-entropy sampling and the linx relaxation*, `arXiv:2612.10952` (`Convex Combinatorial Optimization & Matrix Analysis (math.OC)`)
- **Contribution:** [#18442 — `contributions/2026-12-08_subdeterminant_max_entropy_reduction/NOTE.md`](../contributions/2026-12-08_subdeterminant_max_entropy_reduction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19968` | **Verifier SHA-256:** `9334bd0f280285807869e1b7bf43701f4ba1fdb98daf96d728854875b9d86d15`
- **Verification:** **CLEAN PASS** — `python -W error verify_subdeterminant_max_entropy_reduction.py` -> `CHECKS=76`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SubdeterminantMaxEntropyReduction.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 76 exact-Q rank-factorization minor determinant identities, sparse reflexive generalized inverses (nnz <= r^2), and full P1..P4 Moore-Penrose equations
- Formalized 20 Init-only Lean 4.36.0 theorems proving 2x2 multiplicativity det2_multiplicative, Cauchy-Binet square positivity, and Penrose contractions (ALL_ZERO_BAD)
