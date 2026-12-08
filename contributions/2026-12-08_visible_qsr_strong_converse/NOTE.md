# Cycle #1453 — Strong Converse for Visible Ensemble-Source Quantum State Redistribution

- **Source:** [arXiv:2612.07895](https://arxiv.org/abs/2612.07895) (`quant-ph`, `main.tex`)
- **Author:** Kohdai Kuroiwa (IQC Waterloo / Perimeter Institute)
- **Domain:** Quantum Shannon Theory / Strong Converse & Rényi Entropies

## Core Exact Theorems Verified
1. **Rényi Conjugate Involution ($\alpha \in (1/2, 1)$, Theorem 1):** Writing $\alpha = p/q$ with $q < 2p < 2q$, the conjugate $\beta = \frac{\alpha}{2\alpha - 1} = \frac{p}{2p - q}$ satisfies $\beta > 1$, $\frac{1}{\alpha} + \frac{1}{\beta} = 2$ (cleared: $q + (2p - q) = 2p$), exact involution $\frac{\beta}{2\beta - 1} = \alpha$, and multiplicative gap identity $(\beta - 1)(2\alpha - 1) = 1 - \alpha$.
2. **Threshold Regime Equivalence ($\alpha \in [2/3, 1)$):** Exact equivalence $\alpha \ge 2/3 \iff 3p \ge 2q \iff \beta \le 2$, matching Eq. (12) in Theorem 1.
3. **Achievable Rate Region Reduction (Proposition 1):** Strong subadditivity $S(C|B)_\rho \ge S(C|BX)_\rho$ collapses $\max\{S(C|B)_\rho + S(C|AX)_\rho,\, S(C|BX)_\rho + S(C|AX)_\rho\}$ to $S(C|B)_\rho + S(C|AX)_\rho$.
4. **Purified Limit Identity (Corollary 1, Eq. 873–877):** In the limit $\alpha \to 1^-$,
   $$S(RX|B)_\rho - S(RX|CB)_\rho = (S_{BC} - S_B) + (S_{BRX} - S_{BCRX}) = S(C|B)_\rho + S(C|AX)_\rho.$$
5. **Exponential Strong Converse Decay Rate:** Whenever $(q, c, e)$ violates any boundary inequality by $\delta > 0$, choosing precision margins $2\epsilon_1 + \epsilon_2 < \delta$ guarantees strictly positive exponent $K = \frac{1-\alpha}{2\alpha}(\delta - (2\epsilon_1 + \epsilon_2)) > 0$ so $F_n \le 2^{-K n} \to 0$.
