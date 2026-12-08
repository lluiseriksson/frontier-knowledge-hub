# Cosmological Constraints from Two-Point Clustering Statistics with Multiple Radial Binning Windows (`arXiv:2612.11253`)

- **Cycle:** `#2211` | **Contrib:** `#18877` | **Sweep:** `#20663`
- **Opportunity ID:** `OPP-2026-12-08-20693`
- **Domain:** `Cosmological Two-Point Correlation Estimators (astro-ph.CO)`
- **Python Verifier (`-W error`):** [`verify_landy_szalay_variance_estimator.py`](./verify_landy_szalay_variance_estimator.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=6071b272fe6cd7160ba8e6d0b30b2e411e4fff38cdd5b1bf0db8c65b94ce6c80`
- **Lean 4.36.0 Module:** [`lean/LandySzalayVarianceEstimator.lean`](./lean/LandySzalayVarianceEstimator.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Landy-Szalay baseline cancellation DD - 2DR + RR = (D - R)^2 >= 0 and exact Poisson unclustered vanishing.

- Verified 3 exact-Q radial pair-count distributions confirming exact Landy-Szalay Poisson baseline elimination and lower bound xi >= -1
- Formalized 20 Init-only Lean 4.36.0 theorems including lsNum_separable_eq_sq, lsNum_poisson_excess, and lsNum_unclustered (ALL_ZERO_BAD)
