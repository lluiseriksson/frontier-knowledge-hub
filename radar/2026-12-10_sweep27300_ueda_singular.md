# Sweep #27300 — Ueda-Type Linearization for Singular Curves (`arXiv:2612.09133`, Cycle #3064)

- **Date:** 2026-12-10
- **Paper:** *Ueda-Type Linearization for Singular Curves*, `arXiv:2612.09133` (`Complex Variables & Algebraic Geometry (math.CV; math.AG)`)
- **Contribution:** [#24579 — `contributions/2026-12-10_ueda_singular/NOTE.md`](../contributions/2026-12-10_ueda_singular/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27205` | **Verifier SHA-256:** `273d8e9e10aee2e44293d83c85a8e180390e0999465ba038914145ede23746b7`
- **Verification:** **CLEAN PASS** — `python -W error verify_ueda_singular.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true UedaSingularLinearization.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q complex-analytic suites confirming polynomial interpolation degree <= kappa-1, Euler characteristic telescoping across Z_0..Z_3, and transfer bound ||a|| <= (K/dist)*||g||
- Formalized 20 Init-only Lean 4.36.0 theorems including obstruction_sequence_chi_add, graded_ideal_filtration_step, and uniform_ueda_norm_cleared (ALL_ZERO_BAD)
