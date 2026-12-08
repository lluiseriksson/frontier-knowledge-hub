# Calligraphic Cutting: Discrete Image Resizing with Cuts in Continuous Domain (`arXiv:2612.11431`)

- **Cycle:** `#2140` | **Contrib:** `#18806` | **Sweep:** `#20592`
- **Opportunity ID:** `OPP-2026-12-08-20622`
- **Domain:** `Continuous Domain Image Resizing & Pixel Area Blending (cs.GR, cs.CV)`
- **Python Verifier (`-W error`):** [`verify_calligraphic_cutting_area_invariance.py`](./verify_calligraphic_cutting_area_invariance.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=0b07691b2c250d01c390b9d9541e08e721b54c79341c15d2ef5ca137d43b187f`
- **Lean 4.36.0 Module:** [`lean/CalligraphicCuttingAreaInvariance.lean`](./lean/CalligraphicCuttingAreaInvariance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies continuous strip cut area invariance lambda * Y_M, C^1 quadratic spline nonnegativity, and convex two-pixel color blending.

- Verified 8 exact-Q piecewise-linear cut areas, B(z) quadratic spline continuity, and convex two-pixel resampling weights
- Formalized 20 Init-only Lean 4.36.0 theorems including cutArea_add_height, ccSpline2_nonneg, and colorBlend_upper (ALL_ZERO_BAD)
