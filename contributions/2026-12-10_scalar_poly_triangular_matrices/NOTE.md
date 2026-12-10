# Scalar polynomial functions of triangular matrices over finite fields (`arXiv:2612.15468`)

- **Cycle:** `#3377` | **Contrib:** `#26747` | **Sweep:** `#29838`
- **Opportunity ID:** `OPP-2026-12-10-29743`
- **Domain:** `Rings and Algebras (math.RA)`
- **Python Verifier (`-W error`):** [`verify_scalar_poly_triangular_matrices.py`](./verify_scalar_poly_triangular_matrices.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=26909e044c72f0c82f334a51479dec768a800ba09da6bf4f57b9751aef7f8b3e`
- **Lean 4.36.0 Module:** [`ScalarPolyTriangularMatrices.lean`](./ScalarPolyTriangularMatrices.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Jordan shift nilpotency J_n^n = 0 & dual algebra isomorphism F_q[t]/(t^n) -> F_q[J_n] (lem:nJordan, prop:dualistr), exact univariate permutation criterion x^3 + x vs non-permutation x^3 (len=21 < 27) and null ideal (x^3 - x)^2 on ALL 27 elements of Ut_2(F_3), and n-independent proportions.

- Verified 3 exact finite-field matrix-algebra suites confirming Jordan nilpotency, derivative-nonvanishing permutation criterion on Ut_2(F_3), and n-independent proportions
- Formalized 20 Init-only Lean 4.36.0 theorems including jordan_block_two_sq_zero, scalar_perm_proportion_exponent, and unit_valued_proportion_exponent (ALL_ZERO_BAD)
