# Sweep #20663 — Cosmological Constraints from Two-Point Clustering Statistics with Multiple Radial Binning Windows (`arXiv:2612.11253`, Cycle #2211)

- **Date:** 2026-12-08
- **Paper:** *Cosmological Constraints from Two-Point Clustering Statistics with Multiple Radial Binning Windows*, `arXiv:2612.11253` (`Cosmological Two-Point Correlation Estimators (astro-ph.CO)`)
- **Contribution:** [#18877 — `contributions/2026-12-08_landy_szalay_variance_estimator/NOTE.md`](../contributions/2026-12-08_landy_szalay_variance_estimator/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20693` | **Verifier SHA-256:** `6071b272fe6cd7160ba8e6d0b30b2e411e4fff38cdd5b1bf0db8c65b94ce6c80`
- **Verification:** **CLEAN PASS** — `python -W error verify_landy_szalay_variance_estimator.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LandySzalayVarianceEstimator.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q radial pair-count distributions confirming exact Landy-Szalay Poisson baseline elimination and lower bound xi >= -1
- Formalized 20 Init-only Lean 4.36.0 theorems including lsNum_separable_eq_sq, lsNum_poisson_excess, and lsNum_unclustered (ALL_ZERO_BAD)
