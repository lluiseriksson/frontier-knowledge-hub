# Sweep #20592 — Calligraphic Cutting: Discrete Image Resizing with Cuts in Continuous Domain (`arXiv:2612.11431`, Cycle #2140)

- **Date:** 2026-12-08
- **Paper:** *Calligraphic Cutting: Discrete Image Resizing with Cuts in Continuous Domain*, `arXiv:2612.11431` (`Continuous Domain Image Resizing & Pixel Area Blending (cs.GR, cs.CV)`)
- **Contribution:** [#18806 — `contributions/2026-12-08_calligraphic_cutting_area_invariance/NOTE.md`](../contributions/2026-12-08_calligraphic_cutting_area_invariance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20622` | **Verifier SHA-256:** `0b07691b2c250d01c390b9d9541e08e721b54c79341c15d2ef5ca137d43b187f`
- **Verification:** **CLEAN PASS** — `python -W error verify_calligraphic_cutting_area_invariance.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CalligraphicCuttingAreaInvariance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact-Q piecewise-linear cut areas, B(z) quadratic spline continuity, and convex two-pixel resampling weights
- Formalized 20 Init-only Lean 4.36.0 theorems including cutArea_add_height, ccSpline2_nonneg, and colorBlend_upper (ALL_ZERO_BAD)
