# Sweep #23648 — Skewness parametrization of the valuative tree of a two-dimensional regular local ring (`arXiv:2612.10584`, Cycle #2527)

- **Date:** 2026-12-09
- **Paper:** *Skewness parametrization of the valuative tree of a two-dimensional regular local ring*, `arXiv:2612.10584` (`Commutative Algebra, Valuative Tree & Skewness Invariants (math.AC)`)
- **Contribution:** [#21417 — `contributions/2026-12-09_valuative_tree_skewness/NOTE.md`](../contributions/2026-12-09_valuative_tree_skewness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23553` | **Verifier SHA-256:** `73c13b2210f778f5ed402755aeded4c0f1f6d768d530661bf04ee5e76e5e296c`
- **Verification:** **CLEAN PASS** — `python -W error verify_valuative_tree_skewness.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ValuativeTreeSkewness.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q 2D monomial valuation additivity, normalized skewness supremacy, and intersection multiplicity ratio checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mon_val_prod, ultrametric_shift, and skew_ge_one_gap (ALL_ZERO_BAD)
