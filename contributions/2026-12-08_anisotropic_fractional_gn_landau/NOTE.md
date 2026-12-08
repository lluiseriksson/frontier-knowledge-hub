# arXiv:2612.06324 — Fractional Gagliardo–Nirenberg and Landau Inequalities in Anisotropic Mixed Sobolev Spaces

- **Authors:** Rômulo Damasclin Chaves dos Santos, Delvonei Alves de Andrade
- **arXiv:** `2612.06324`
- **Contribution ID:** `2026-12-08_anisotropic_fractional_gn_landau`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Corrected anisotropic homogeneity law (`eq:homogeneity-correct`, `thm:gn`): $\frac{1}{q} = \frac{\alpha_i m}{D_\alpha} + \frac{1-\theta}{r} + \theta\left(\frac{1}{p} - \frac{\nu}{D_\alpha}\right)$ where $D_\alpha = \sum_{j=1}^k \alpha_j$.
2. Exact Littlewood–Paley / Bernstein scaling cancellation identity (`line 272`): $\alpha_i m + D_\alpha\left[(1-\theta)\left(\frac{1}{r} - \frac{1}{q}\right) + \theta\left(\frac{1}{p} - \frac{1}{q}\right)\right] = \theta \nu$, plus exact isotropic reduction ($\alpha_1=\cdots=\alpha_k=1 \implies D_\alpha=k$) and interpolation threshold $\theta \in [\alpha_i m / \nu, 1]$.
3. First-order $L^\infty$ Landau specialization (`cor:first-order`, `eq:theta-Landau`): $m=1, q=r=\infty \implies \theta = \alpha_i / (\nu - D_\alpha/p) \le 1$ throughout subcritical regime $\nu p > D_\alpha$.
4. Critical regime $\nu p = D_\alpha$, anisotropic dilation $T_\lambda^\alpha x = (\lambda^{\alpha_1} x_1, \dots, \lambda^{\alpha_k} x_k)$ Jacobian $\lambda^{D_\alpha}$, and neural approximation rate $\nu / d_\alpha$.
