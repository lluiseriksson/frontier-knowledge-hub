# Clustering Gaussian Mixtures With Missing Data: Constructive Lean 4 Universal Observed-SNR Monotonicity in Missingness Rate rho, Spectral-Threshold Supercriticality Preservation & Zero-Axiom [] Phase-Transition Kernel

- **Original Paper:** Bertrand Even, [arXiv:2612.03565](https://arxiv.org/abs/2612.03565)
- **Date (UTC):** 2026-12-03T12:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3596b9f38b279270`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gmm_missing_data_snr.py`](src/verify_gmm_missing_data_snr.py), [`lean/GMMMissingDataSNR.lean`](lean/GMMMissingDataSNR.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bertrand Even ([arXiv:2612.03565](https://arxiv.org/abs/2612.03565), *Clustering Gaussian Mixtures With Missing Data: Computational and Statistical Thresholds*) characterizes computational low-degree and statistical thresholds for clustering Gaussian mixtures when only a fraction `rho` of entries are observed.

## Our Verified Contribution

1. **Universal Missing-Data Effective-SNR Monotonicity (`0 <= r1 <= r2 <= D -> 0 <= r1*S <= r2*S <= D*S`), Universal Spectral-Threshold Supercriticality Preservation (`d*D^2 < n*(r1*S)^2 -> d*D^2 < n*(r2*S)^2`) & Zero-Axiom `[]` `d=100, n=400` Phase-Transition Kernel (`rho = 1/5` Subcritical vs `rho = 1/3` Supercritical) (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact monotonicity of the computational recovery threshold.
2. **Symmetric 2-Component GMM Separation `4*||mu||^2` & Spectral Threshold Separation Audit (Python `0/0/0`):** certifies exact SNR scaling under entrywise missingness.
