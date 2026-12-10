# Sweep #27783 — Frobeniusian Invariants of Solvable Lie Groups (`arXiv:2612.09042`, Cycle #3102)

- **Date:** 2026-12-10
- **Paper:** *Frobeniusian Invariants of Solvable Lie Groups*, `arXiv:2612.09042` (`Differential Geometry (math.DG)`)
- **Contribution:** [#24992 — `contributions/2026-12-10_frobeniusian_solvable_lie/NOTE.md`](../contributions/2026-12-10_frobeniusian_solvable_lie/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27688` | **Verifier SHA-256:** `f4520a86c75a2c9788bb4fbd00a72846b9daea0f798fa9e7b1f8910f59d6787a`
- **Verification:** **CLEAN PASS** — `python -W error verify_frobeniusian_solvable_lie.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FrobeniusianSolvableLie.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q solvable Lie-algebra suites confirming aff(1) Frobenius 2-form nondegeneracy, derived-subalgebra stabilizer extension, and exact 3D solvable Jacobi annihilation
- Formalized 20 Init-only Lean 4.36.0 theorems including solvable_jacobi_2d, Frobenius_stabilizer_kernel_eval, and affine_bracket_skew (ALL_ZERO_BAD)
