# Gaussian Fluctuations of Measurable Observables of Stochastic Partial Differential Equations (`arXiv:2612.17288`)

- **Cycle:** `#3495` | **Contrib:** `#27250` | **Sweep:** `#30401`
- **Opportunity ID:** `OPP-2026-12-11-30306`
- **Domain:** `Probability (math.PR)`
- **Python Verifier (`-W error`):** [`verify_spde_gaussian_fluctuations.py`](./verify_spde_gaussian_fluctuations.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5416dec130358641d15b1691b1bd0fb8c78141bb1e1bb2f9e3cc711bbce3295b`
- **Lean 4.36.0 Module:** [`SpdeGaussianFluctuations.lean`](./SpdeGaussianFluctuations.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies quantitative SPDE spatial-average Kolmogorov CLT rates (wave R^{1 - p/2} for p in (2, 3] with Stein/Chen-Shao factor 150 = 2*75 and heat R^{-1/2} for p > 4), finite-speed lightcone disjointness |x - x'| > 2t, and m_t = floor(2t) + 1 localization blocks.

- Verified 3 exact-Q SPDE CLT suites confirming Kolmogorov rate exponents, finite-propagation lightcone area t^2 & disjointness, and R^(-1/2) variance scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including lightcone_disjoint_gap, wave_moment_exponent_twice, and rate_halving_squared (ALL_ZERO_BAD)
