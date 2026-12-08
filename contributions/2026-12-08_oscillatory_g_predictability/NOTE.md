# Notes on arXiv:2612.08609 — Oscillatory Predictability & Uniqueness of Finite-Variation Decompositions under $G$-Expectation

- **arXiv ID:** `2612.08609`
- **Title:** *Predictability and Uniqueness of Finite-Variation Decompositions under $G$-Expectation*
- **Author:** Yongsheng Song
- **Domain:** Nonlinear Expectations / Stochastic Calculus (`math.PR`)

## Core Mathematical Structure Verified

1. **Centered Bounded Oscillatory Functional (`eq:functional`, `prop:kernel`):**
   On $k \ge 1$ and $\lambda \in (0, 1)$, let $J_{k,\lambda} = \bigcup_{j=0}^{k-1} (\frac{jT}{k}, \frac{(j+\lambda)T}{k}]$ and $\delta_{k,\lambda}(s) = (1-\lambda)\delta^+_{k,\lambda}(s) - \lambda \delta^-_{k,\lambda}(s) = \mathbf{1}_{J_{k,\lambda}}(s) - \lambda$. Then $|\delta_{k,\lambda}| \le 1$, each cell mean $\int_{jT/k}^{(j+1)T/k} \delta_{k,\lambda}(s)\,\mathrm{d}s = 0$, and $\mathcal{D}(A) = \sup_{|\theta|\le 1} \sup_{\lambda \in (0,1)} \limsup_{k\to\infty} \hat{\mathbb{E}}[|\int_0^T \theta_s \delta_{k,\lambda}(s)\,\mathrm{d}A_s|]$ obeys $0 \le \mathcal{D}(A) \le \hat{\mathbb{E}}[V_T(A)]$. Every Lebesgue time-integral $\int_0^t f_s\,\mathrm{d}s$ ($f \in M_G^1$) belongs to $\ker \mathcal{D}$ with exact step-boundary oscillation decay $O(1/k)$.

2. **Localized Separation Inequality & Uniqueness (`thm:separation`, `cor:positive`, `thm:unique`):**
   For nonincreasing continuous $G$-martingales $K, L \in \mathcal{K}$ and difference $R = L - K$, monotonicity gives $I_k = \int_{J_{k,\lambda}\cap (0,t]} \mathrm{d}R_s \le -\int_{J_{k,\lambda}}\mathrm{d}K_s$ (`>= 0`) and $\lambda R_t^+ \le |\lambda R_t - I_k| - \int_{J_{k,\lambda}} \mathrm{d}K_s$ via $x^+ \le |x - y| + y^+$, implying:
   $$d_\lambda(\mathbf{1}_{(0,t]}\cdot R) \ge \lambda \max\{\mathbb{E}_{P_h}[R_t^+], \mathbb{E}_{P_h}[R_t^-]\}.$$
   Hence $\ker \mathcal{D} \cap (\mathcal{K} - \mathcal{K}) = \{0\}$ (and $0 < \mathcal{D}(K) \le \hat{\mathbb{E}}[-K_T]$ for nonzero $K \in \mathcal{K}$), guaranteeing uniqueness of $A = P + K$ without closure under Jordan decomposition.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_oscillatory_g_predictability.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/OscillatoryGPredictability.lean` (`20` constructive `Init`-only theorems in `namespace OscillatoryGPredictability`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
