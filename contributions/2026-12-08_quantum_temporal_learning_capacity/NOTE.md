# Cycle #1463 — Learning Capacity of Noisy Quantum Temporal Processors

- **Source:** [arXiv:2612.07737](https://arxiv.org/abs/2612.07737) (`quant-ph`, `paper.tex`)
- **Authors:** Haochen Jay Li, Weijie Xiong, Thiparat Chotibut, Supanut Thanasilp, Graeme D. Berk, Francesco Tacchino, Jayne Thompson, Mile Gu, Yudai Suzuki
- **Domain:** Quantum Machine Learning / Reservoir Computing & Information Theory

## Core Exact Theorems Verified
1. **Population Risk Identity (Eq. 1080–1082):** For standardized target $Y$ ($\mathbb{E}[Y^2]=1$) and centered readout features from $d_R = 2^{n_R}$-dimensional states $\rho_{R|X_{1:k}}$, bounded-norm regression minimizes $\epsilon_{\mathrm{ideal}} = 1 + \mathbf{w}^\top \Sigma \mathbf{w} - 2 \mathbb{E}[Y \hat Y_{\mathrm{ideal}}]$, with maximum covariance $|\mathbb{E}[Y \hat Y_{\mathrm{ideal}}]| \le W \sqrt{d_R A_Q(Y:R)}$.
2. **Necessary Alignment Condition (Theorem 1):** Any bounded-norm linear readout ($\|\mathbf{w}\|_2 \le W$) satisfies
   $$\epsilon_{\mathrm{ideal}}^*(W) \ge \bigl[\max\bigl\{0,\, 1 - W\sqrt{d_R A_Q(Y:R)}\bigr\}\bigr]^2,$$
   hence achieving error $\epsilon_{\mathrm{ideal}}^*(W) \le \epsilon \in [0, 1)$ requires $A_Q(Y:R) \ge \frac{(1 - \sqrt{\epsilon})^2}{d_R W^2}$.
3. **Sufficient Condition via Covariance Spectrum (Theorem 2):** If $\lambda_{\max}(\Sigma) \le \Lambda$, setting $\xi = \min\{W, \sqrt{d_R A_Q(Y:R)}/\Lambda\}$ yields $\epsilon_{\mathrm{ideal}}^*(W) \le 1 - 2\xi\sqrt{d_R A_Q(Y:R)} + \Lambda \xi^2$, guaranteeing $\epsilon_{\mathrm{ideal}}^*(W) \le \epsilon$ whenever $A_Q \ge \frac{\Lambda(1-\epsilon)}{d_R}$ (for $W \ge W_\epsilon = \sqrt{(1-\epsilon)/\Lambda}$) or $A_Q \ge \frac{1}{d_R}\bigl(\frac{1-\epsilon+\Lambda W^2}{2W}\bigr)^2$ (for $W < W_\epsilon$).
4. **Quadratic Holevo Quantity Exact Identities (Definition 2 & Lemma 1):** With quadratic entropy $S_Q(\rho) = 1 - \mathrm{Tr}(\rho^2)$,
   $$\chi_Q(Z:R) = S_Q(\bar\rho_R) - \mathbb{E}_Z[S_Q(\bar\rho_{R|Z})] = \mathbb{E}_Z[\mathrm{Tr}(\bar\rho_{R|Z}^2)] - \mathrm{Tr}(\bar\rho_R^2) = \mathbb{E}_Z\bigl[\|\bar\rho_{R|Z} - \bar\rho_R\|_{\mathrm{HS}}^2\bigr] \ge 0.$$
