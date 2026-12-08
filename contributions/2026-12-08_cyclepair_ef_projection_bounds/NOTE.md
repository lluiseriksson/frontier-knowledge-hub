# CyclePair-EF: Cardiac Cycle-Aware Prototype Reasoning over Ventricular Volume Changes for Left Ventricular Ejection Fraction Estimation (`arXiv:2612.11489`)

- **Cycle:** `#2119` | **Contrib:** `#18785` | **Sweep:** `#20571`
- **Opportunity ID:** `OPP-2026-12-08-20601`
- **Domain:** `Cardiac Prototype Projection & Ejection Fraction (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_cyclepair_ef_projection_bounds.py`](./verify_cyclepair_ef_projection_bounds.py) — `CHECKS=5`, `OVERALL: ALL PASS`, `CERT_SHA256=bf7e48a8fa05fb97f25f53f058bc41f1d87c7bf59221277de484dd141d54f0ef`
- **Lean 4.36.0 Module:** [`lean/CyclePairEfProjectionBounds.lean`](./lean/CyclePairEfProjectionBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies affine prototype axis scalar projection alpha(p^L) = 0, alpha(p^R) = 1, alpha(mid) = 1/2 and bounded periodic midpoint score.

- Verified 5 exact-Q Q^3 prototype segment projections and periodic dual-signal EF score averages
- Formalized 20 Init-only Lean 4.36.0 theorems including projNum_at_right, projNum_le_den, and perMid2_upper (ALL_ZERO_BAD)
