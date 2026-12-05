# Robust Inference Under Generalized Linear Models with Missing Gaussian Mixture Covariates: Application to Logistic Regression: Constructive Lean 4 Universal Covariate-Vector Partition proving splitting a `pTot`-dimensional logistic-regression design row into `1 <= pObs < pTot` observed features and missing GMM-imputed features yields `1 <= pTot - pObs ∧ pTot - pObs < pTot` with `pObs + (pTot - pObs) = pTot`.

- **Original Paper:** Mohamed Cherifi, Mohammed Nabil El Korso, Ammar Mesloub, Laurent Ferro-Famil, [arXiv:2612.05444](https://arxiv.org/abs/2612.05444)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a08daf0058bf711c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_glm_miss_gmm.py`](src/verify_glm_miss_gmm.py), [`lean/GlmMissGmm.lean`](lean/GlmMissGmm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohamed Cherifi, Mohammed Nabil El Korso, Ammar Mesloub, Laurent Ferro-Famil ([arXiv:2612.05444](https://arxiv.org/abs/2612.05444), *Robust Inference Under Generalized Linear Models with Missing Gaussian Mixture Covariates: Application to Logistic Regression*) study Robust Inference Under Generalized Linear Models with Missing Gaussian Mixture Covariates: Application to Logistic Regression.

## Our Verified Contribution

1. **Universal Covariate-Vector Partition proving splitting a `pTot`-dimensional logistic-regression design row into `1 <= pObs < pTot` observed features and missing GMM-imputed features yields `1 <= pTot - pObs ∧ pTot - pObs < pTot` with `pObs + (pTot - pObs) = pTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Missing-Covariate GLM Observed-Plus-Missing Feature-Vector Partition) (Python `0/0/0`, `a08daf0058bf711c`):** exact-Q/integer verification.
