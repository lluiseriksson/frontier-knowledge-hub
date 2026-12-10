# Sweep #29878 — Conformal Uncertainty Calibration for 3D Gaussian Splatting (`arXiv:2612.15426`, Cycle #3417)

- **Date:** 2026-12-10
- **Paper:** *Conformal Uncertainty Calibration for 3D Gaussian Splatting*, `arXiv:2612.15426` (`Computer Vision and Pattern Recognition (cs.CV); Machine Learning (cs.LG)`)
- **Contribution:** [#26787 — `contributions/2026-12-10_conformal_uncertainty_3dgs/NOTE.md`](../contributions/2026-12-10_conformal_uncertainty_3dgs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29783` | **Verifier SHA-256:** `cbdddac4e9cbd8940167be36675f79d218aa300e39be05fe8a14990c55cd084c`
- **Verification:** **CLEAN PASS** — `python -W error verify_conformal_uncertainty_3dgs.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConformalUncertainty3dgs.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q conformal-3DGS suites confirming pairwise alpha-variance equivalence, split conformal coverage >= 0.90 across N=19..99, and monotonic interval widths
- Formalized 20 Init-only Lean 4.36.0 theorems including two_splat_variance_nonneg, constant_color_zero_variance, and conformal_interval_centered (ALL_ZERO_BAD)
