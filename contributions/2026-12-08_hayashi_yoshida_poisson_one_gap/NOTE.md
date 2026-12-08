# Notes on arXiv:2612.07201 — One-Gap Phenomenon and Moderate-Deviation $n^{1/6}$ Threshold for Poisson-Sampled Hayashi--Yoshida Estimators

- **arXiv ID:** `2612.07201`
- **Title:** *Moderate Deviations and the One-Gap Phenomenon for the Hayashi--Yoshida Estimator under Poisson Sampling*
- **Authors:** Hacene Djellout, Sen Yang
- **Domain:** High-Frequency Econometrics / Large & Moderate Deviations (`math.PR`, `math.ST`, `q-fin.ST`)

## Core Mathematical Structure Verified

1. **Inspection-Paradox Doubling & Exact Conditional Variance Decomposition (`thm:VP`, `eq:VP`, `eq:VP-local`–`eq:VP-integral`):**
   With independent Poisson observation intensities $n\lambda_1, n\lambda_2$ on $[0, 1]$, put $S = \lambda_1 + \lambda_2$ and $\Pi = \lambda_1^2 + \lambda_1\lambda_2 + \lambda_2^2$. The limiting variance is:
   $$V_P = \frac{2S}{\lambda_1\lambda_2}\sigma_1^2\sigma_2^2 + \frac{2\Pi}{\lambda_1\lambda_2 S}\sigma_1^2\sigma_2^2\rho^2 = \sigma_1^2\sigma_2^2\left[\left(\frac{2}{\lambda_1}+\frac{2}{\lambda_2}\right) + \left(\frac{2}{\lambda_1}+\frac{2}{\lambda_2}-\frac{2}{\lambda_1+\lambda_2}\right)\rho^2\right].$$
   At equal intensity $\lambda_1 = \lambda_2 = 1$, $V_P = (4 + 3\rho^2)\sigma_1^2\sigma_2^2 = 2V_{\text{even--odd}}$ identically across all $(\sigma_1,\sigma_2,\rho)$. On arbitrary irregular realizations $(I_i), (J_j)$ covering $(0, 1]$, the local Isserlis--Wick piece sum $\sum_p (\sigma_1^2\sigma_2^2 |I_p||J_p| + \sigma_1^2\sigma_2^2\rho^2 |K_p||I_p \cup J_p|)$ equals the exact overhang integral $\int_0^1 (\sigma_1^2\sigma_2^2 h_1(t) + \sigma_1^2\sigma_2^2\rho^2 h_2(t))\,\mathrm{d}t$.

2. **Schur Conditional Matrix Bound & Long-Gap Rayleigh Extremum (`lem:piece`, `lem:window`):**
   Conditioned on grids $\mathcal{T}_n$, $C_n^P = \boldsymbol{\zeta}^T G_n(\mathcal{T}_n) \boldsymbol{\zeta}$ with $\|G_n(\mathcal{T}_n)\| \le 3\overline{\sigma}^2 g_n(\mathcal{T}_n)$ via Schur's test ($\sum_{j \in O(i)} |J_j| \le |I_i| + 2g_n \le 3g_n$). Any single Poisson gap of length $|W|$ produces eigenvalues $\mu_{\max} \ge \frac{1}{2}\varkappa_+ |W|$ and $\mu_{\min} \le -\frac{1}{2}\varkappa_- |W|$ where $\varkappa_\pm = \sigma_1\sigma_2(1\pm\rho)$.

3. **Critical $n^{1/6}$ Moderate-Deviation Crossover (`prop:biggap`, `prop:PoissonMDP`):**
   Balancing the one-gap cost exponent $n^{1/4}\beta_n^{1/2}$ against the Gaussian MDP speed $\beta_n^2$ solves $\beta_n^{3/2} = n^{1/4} \iff \beta_n = n^{1/6}$ (`1/6 + 2*(1/4) ...`: exact exponents $2 \cdot \frac{1}{6} = \frac{1}{4} + \frac{1}{2} \cdot \frac{1}{6} = \frac{1}{3}$). Thus the Gaussian MDP holds for $\beta_n = o(n^{1/6})$ and breaks down for $\beta_n \gg n^{1/6}$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_hayashi_yoshida_poisson_one_gap.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/HayashiYoshidaPoissonOneGap.lean` (`20` constructive `Init`-only theorems in `namespace HayashiYoshidaPoissonOneGap`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
