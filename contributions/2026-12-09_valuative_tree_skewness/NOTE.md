# Skewness parametrization of the valuative tree of a two-dimensional regular local ring (`arXiv:2612.10584`)

- **Cycle:** `#2527` | **Contrib:** `#21417` | **Sweep:** `#23648`
- **Opportunity ID:** `OPP-2026-12-09-23553`
- **Domain:** `Commutative Algebra, Valuative Tree & Skewness Invariants (math.AC)`
- **Python Verifier (`-W error`):** [`verify_valuative_tree_skewness.py`](./verify_valuative_tree_skewness.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=73c13b2210f778f5ed402755aeded4c0f1f6d768d530661bf04ee5e76e5e296c`
- **Lean 4.36.0 Module:** [`lean/ValuativeTreeSkewness.lean`](./lean/ValuativeTreeSkewness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies monomial discrete valuation multiplicativity v(fg) = v(f) + v(g), ultrametric additivity, and skewness multiplicity ratio.

- Verified 3 exact-Q 2D monomial valuation additivity, normalized skewness supremacy, and intersection multiplicity ratio checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mon_val_prod, ultrametric_shift, and skew_ge_one_gap (ALL_ZERO_BAD)
