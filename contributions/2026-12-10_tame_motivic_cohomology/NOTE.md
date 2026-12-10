# Tame Subgroups of Ramified Etale Motivic Cohomology with p-Torsion Coefficients in Characteristic p > 0 (`arXiv:2612.09273`)

- **Cycle:** `#3023` | **Contrib:** `#24538` | **Sweep:** `#27259`
- **Opportunity ID:** `OPP-2026-12-10-27164`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_tame_motivic.py`](./verify_tame_motivic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=eea1f24ab11952452b987c4ab757f55365c64782dc541d1f10194df3ad8c6b17`
- **Lean 4.36.0 Module:** [`TameMotivicCohomology.lean`](./TameMotivicCohomology.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Artin-Schreier-Witt F - 1 exactness |ker| * |im| = p^2 over F_{p^2} eq:log dRW, Gysin length additivity and bidegree twist invariance (n+1) - n = 1 (*), and A^1-invariant subpresheaf intersection closure prop:h^0 motivic cond.

- Verified 3 exact finite-field/cohomological suites covering p=3,5,7 Artin-Schreier kernels, Gysin exact-sequence p^m-torsion lengths, and subsheaf intersection lattices
- Formalized 20 Init-only Lean 4.36.0 theorems including gysin_exact_len_add, bidegree_gysin_lower_shift, and verschiebung_index_cancel (ALL_ZERO_BAD)
