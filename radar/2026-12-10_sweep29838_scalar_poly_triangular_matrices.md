# Sweep #29838 — Scalar polynomial functions of triangular matrices over finite fields (`arXiv:2612.15468`, Cycle #3377)

- **Date:** 2026-12-10
- **Paper:** *Scalar polynomial functions of triangular matrices over finite fields*, `arXiv:2612.15468` (`Rings and Algebras (math.RA)`)
- **Contribution:** [#26747 — `contributions/2026-12-10_scalar_poly_triangular_matrices/NOTE.md`](../contributions/2026-12-10_scalar_poly_triangular_matrices/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29743` | **Verifier SHA-256:** `26909e044c72f0c82f334a51479dec768a800ba09da6bf4f57b9751aef7f8b3e`
- **Verification:** **CLEAN PASS** — `python -W error verify_scalar_poly_triangular_matrices.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ScalarPolyTriangularMatrices.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact finite-field matrix-algebra suites confirming Jordan nilpotency, derivative-nonvanishing permutation criterion on Ut_2(F_3), and n-independent proportions
- Formalized 20 Init-only Lean 4.36.0 theorems including jordan_block_two_sq_zero, scalar_perm_proportion_exponent, and unit_valued_proportion_exponent (ALL_ZERO_BAD)
