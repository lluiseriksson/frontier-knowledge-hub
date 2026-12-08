# Settling Pure Differentially Private Covariance Estimation (`arXiv:2612.11336`)

- **Cycle:** `#1858` | **Contrib:** `#18369` | **Domain:** `cs.LG` (Machine Learning & Differential Privacy)
- **Paper:** *Settling Pure Differentially Private Covariance Estimation*, `arXiv:2612.11336`
- **Python Verifier:** [`verify_pure_dp_covariance_estimation.py`](./verify_pure_dp_covariance_estimation.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/PureDpCovarianceEstimation.lean`](./lean/PureDpCovarianceEstimation.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Pure DP Packing & Composition Bounds (`Lem. packing-dp`, `Lem. composition`):** For $N$ pairwise $\ell$-adjacent datasets $X_1, \dots, X_N$ producing disjoint $\alpha$-separated covariance outputs $\theta_1, \dots, \theta_N$, pure $(\varepsilon, 0)$-DP forbids simultaneous high acceptance probability above $\frac{1}{N} e^{\varepsilon \ell}$, driving optimal $d \times d$ covariance sample complexity.
2. **Laurent--Massart $\chi_k^2$ Concentration (`Lem. chi-squared`):** Left-tail quadratic deviation $\mathbb{P}[k - X \ge 2\sqrt{kt}] \le e^{-t}$ matched by algebraic polynomial moment brackets over $\mathbb{Q}$.
3. **Sample Covariance PSD & Frobenius Trace Duality:** Exact rational Gram-matrix covariance $\hat{\Sigma} = \frac{1}{n} \sum_{i=1}^n x_i x_i^T \succeq 0$, trace conservation $\operatorname{tr}(\hat{\Sigma}) = \frac{1}{n}\sum_i \|x_i\|_2^2$, and $(\varepsilon, \delta)$ Gaussian variance budget $2 \Delta_{f,2}^2 \log(2/\delta)/\varepsilon^2$.
