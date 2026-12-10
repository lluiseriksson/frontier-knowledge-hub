# Conformal Uncertainty Calibration for 3D Gaussian Splatting (`arXiv:2612.15426`)

- **Cycle:** `#3417` | **Contrib:** `#26787` | **Sweep:** `#29878`
- **Opportunity ID:** `OPP-2026-12-10-29783`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_conformal_uncertainty_3dgs.py`](./verify_conformal_uncertainty_3dgs.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cbdddac4e9cbd8940167be36675f79d218aa300e39be05fe8a14990c55cd084c`
- **Lean 4.36.0 Module:** [`ConformalUncertainty3dgs.lean`](./ConformalUncertainty3dgs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies alpha-composited 3DGS color & depth variance exact pairwise decomposition Var = (1/W^2) sum_{j<k} w_j w_k (c_j - c_k)^2 (eq:color-variance), finite-sample split conformal quantile rank guarantee >= 1 - eps, and interval width monotonicity.

- Verified 3 exact-Q conformal-3DGS suites confirming pairwise alpha-variance equivalence, split conformal coverage >= 0.90 across N=19..99, and monotonic interval widths
- Formalized 20 Init-only Lean 4.36.0 theorems including two_splat_variance_nonneg, constant_color_zero_variance, and conformal_interval_centered (ALL_ZERO_BAD)
