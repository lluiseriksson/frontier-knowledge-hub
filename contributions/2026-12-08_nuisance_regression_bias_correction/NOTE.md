# Mobile 3-D Facial Phenotyping for Severe Obstructive Sleep Apnea: Prediction Model Development and Repeatability Assessment (`arXiv:2612.11585`)

- **Cycle:** `#2061` | **Contrib:** `#18572` | **Sweep:** `#20068`
- **Opportunity ID:** `OPP-2026-12-08-20098`
- **Domain:** `Clinical Morphometric Phenotyping & Bias Correction (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_nuisance_regression_bias_correction.py`](./verify_nuisance_regression_bias_correction.py) — `CHECKS=9`, `OVERALL: ALL PASS`, `CERT_SHA256=f223301a7cc2fa722978ef0ad1e9a74ef00095227a62feda9a68c0a28681f7ee`
- **Lean 4.36.0 Module:** [`lean/NuisanceRegressionBiasCorrection.lean`](./lean/NuisanceRegressionBiasCorrection.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies repeat-anchored linear nuisance regression correction z^* = T(z) - (T(q)-q_0)^T beta, reference fixed points, and confounding shift invariance.

- Verified 9 exact-Q reference fixed points, linear confounding shift cancellations, and 3-feature auxiliary projections
- Formalized 20 Init-only Lean 4.36.0 theorems including correct1_at_ref, correct1_nuisance_invariant, and absErr_symm (ALL_ZERO_BAD)
