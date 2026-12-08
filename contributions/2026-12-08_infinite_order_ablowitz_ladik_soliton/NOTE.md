# arXiv:2612.08515 — An Infinite-Order Ablowitz-Ladik Soliton

- **arXiv:** `2612.08515`
- **Contribution ID:** `2026-12-08_infinite-order-ablowitz-ladik-soliton-08515`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only Lean 4.36.0 theorems covering:
1. Discrete AL scattering dispersion identity $\Omega(\lambda) = \lambda^2 + \lambda^{-2} - 2 = (\lambda - \lambda^{-1})^2 = 4s^2$ (`eq:intro-ZS-ladder`) verified on exact rational eigenvalues $\lambda = p/q > 1$.
2. Exact Bohr-Sommerfeld semicircular spectral ladder $s_j^2 = a^2(1 - (j + 1/2)/N)$ summation $\sum_{j=0}^{N-1} s_j^2 = a^2 N / 2$, collapsing midpoint rapidity scaling $a = c/N \implies \lim_{N\to\infty} \sum_{j=0}^{N-1} \alpha_j = 2c/3 = \sigma$, and Talanov collapse time ratio $t_f / \pi = N / (4 a^2)$.
3. Exact logarithmic mass conservation identity $\sum_{n\in\mathbb Z}\log(1+|q_n|^2) = 4\sum_{j=0}^{N-1}\alpha_j$ at focusing $|q_0(t_f)| = \sinh(2\sum\alpha_j)$ (`eq:intro-peak`) via exact rational Chebyshev/hyperbolic $\sinh(2k\alpha)$ polynomials in $e^\alpha = \lambda = p/q \in \mathbb Q$.
4. Painlevé-III $D_6$ Bäcklund parameter chain $(\alpha_n, \beta_n, \gamma, \delta) = (2n - 1, 1 - 2n, 1, -1)$, invariance $\alpha_n + \beta_n = 0$, shift $\alpha_{n+1} - \alpha_n = 2$, and algebraic angle-update $\tan(\theta_{n+1} - \theta_n) = v_n$ tangent-addition law.
