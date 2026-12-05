# Sweep #6596 — Robust Inference Under Generalized Linear Models with Missing Gaussian Mixture Covariates: Application to Logistic Regression: Constructive Lean 4 Universal Covariate-Vector Partition proving splitting a `pTot`-dimensional logistic-regression design row into `1 <= pObs < pTot` observed features and missing GMM-imputed features yields `1 <= pTot - pObs ∧ pTot - pObs < pTot` with `pObs + (pTot - pObs) = pTot`. (`arXiv:2612.05444`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Mohamed Cherifi, Mohammed Nabil El Korso, Ammar Mesloub, Laurent Ferro-Famil ([arXiv:2612.05444](https://arxiv.org/abs/2612.05444))
- **Contribution:** `contributions/2026-12-04_glm-miss-gmm-lean` (#6335)
- **Verification:** Python `0/0/0` (`a08daf0058bf711c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Covariate-Vector Partition proving splitting a `pTot`-dimensional logistic-regression design row into `1 <= pObs < pTot` observed features and missing GMM-imputed features yields `1 <= pTot - pObs ∧ pTot - pObs < pTot` with `pObs + (pTot - pObs) = pTot`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Missing-Covariate GLM Observed-Plus-Missing Feature-Vector Partition) (`0/0/0`):** exact arithmetic audit (`a08daf0058bf711c`).
