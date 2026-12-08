# Sweep #20068 — Mobile 3-D Facial Phenotyping for Severe Obstructive Sleep Apnea: Prediction Model Development and Repeatability Assessment (`arXiv:2612.11585`, Cycle #2061)

- **Date:** 2026-12-08
- **Paper:** *Mobile 3-D Facial Phenotyping for Severe Obstructive Sleep Apnea: Prediction Model Development and Repeatability Assessment*, `arXiv:2612.11585` (`Clinical Morphometric Phenotyping & Bias Correction (cs.CV)`)
- **Contribution:** [#18572 — `contributions/2026-12-08_nuisance_regression_bias_correction/NOTE.md`](../contributions/2026-12-08_nuisance_regression_bias_correction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20098` | **Verifier SHA-256:** `f223301a7cc2fa722978ef0ad1e9a74ef00095227a62feda9a68c0a28681f7ee`
- **Verification:** **CLEAN PASS** — `python -W error verify_nuisance_regression_bias_correction.py` -> `CHECKS=9`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NuisanceRegressionBiasCorrection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 9 exact-Q reference fixed points, linear confounding shift cancellations, and 3-feature auxiliary projections
- Formalized 20 Init-only Lean 4.36.0 theorems including correct1_at_ref, correct1_nuisance_invariant, and absErr_symm (ALL_ZERO_BAD)
