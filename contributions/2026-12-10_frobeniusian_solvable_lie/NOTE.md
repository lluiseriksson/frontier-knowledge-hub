# Frobeniusian Invariants of Solvable Lie Groups (`arXiv:2612.09042`)

- **Cycle:** `#3102` | **Contrib:** `#24992` | **Sweep:** `#27783`
- **Opportunity ID:** `OPP-2026-12-10-27688`
- **Domain:** `Differential Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_frobeniusian_solvable_lie.py`](./verify_frobeniusian_solvable_lie.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f4520a86c75a2c9788bb4fbd00a72846b9daea0f798fa9e7b1f8910f59d6787a`
- **Lean 4.36.0 Module:** [`FrobeniusianSolvableLie.lean`](./FrobeniusianSolvableLie.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Frobeniusian coadjoint eigenvector criterion alpha o ad_X = alpha p:eigen, stabilizer kernel inclusion p:basic/t:derived, and 3D solvable Jacobi identity.

- Verified 3 exact-Q solvable Lie-algebra suites confirming aff(1) Frobenius 2-form nondegeneracy, derived-subalgebra stabilizer extension, and exact 3D solvable Jacobi annihilation
- Formalized 20 Init-only Lean 4.36.0 theorems including solvable_jacobi_2d, Frobenius_stabilizer_kernel_eval, and affine_bracket_skew (ALL_ZERO_BAD)
