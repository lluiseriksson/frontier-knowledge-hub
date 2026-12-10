# Ueda-Type Linearization for Singular Curves (`arXiv:2612.09133`)

- **Cycle:** `#3064` | **Contrib:** `#24579` | **Sweep:** `#27300`
- **Opportunity ID:** `OPP-2026-12-10-27205`
- **Domain:** `Complex Variables & Algebraic Geometry (math.CV; math.AG)`
- **Python Verifier (`-W error`):** [`verify_ueda_singular.py`](./verify_ueda_singular.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=273d8e9e10aee2e44293d83c85a8e180390e0999465ba038914145ede23746b7`
- **Lean 4.36.0 Module:** [`UedaSingularLinearization.lean`](./UedaSingularLinearization.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact cubic Lagrange interpolation lem:cauchy-interpolation, sup-norm bound eq:lagrange-bound, obstruction sequence Euler additivity eq:obstruction-sequence, and uniform Ueda norm transfer.

- Verified 3 exact-Q complex-analytic suites confirming polynomial interpolation degree <= kappa-1, Euler characteristic telescoping across Z_0..Z_3, and transfer bound ||a|| <= (K/dist)*||g||
- Formalized 20 Init-only Lean 4.36.0 theorems including obstruction_sequence_chi_add, graded_ideal_filtration_step, and uniform_ueda_norm_cleared (ALL_ZERO_BAD)
