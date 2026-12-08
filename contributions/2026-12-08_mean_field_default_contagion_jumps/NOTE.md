# Mean-Field Default Contagion with Common Jumps from Independent Heavy-Tailed Shocks (Cycle #1489)

- **Source paper:** `arXiv:2612.07323` (*A mean-field model of default contagion: common jumps from independent shocks*)
- **Verification suite:** [verify_mean_field_default_contagion.py](verify_mean_field_default_contagion.py) (exact `fractions.Fraction` heavy-tail moment integration, scaling trichotomy, default contagion pushforward, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [MeanFieldDefaultContagion.lean](lean/MeanFieldDefaultContagion.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

For an $N$-firm equity particle system $(X_k^{i,N})$ evolving on time grid $t_k = k\Delta_N$ with common noise $\sigma_0 \epsilon_k^{0,N}$, idiosyncratic shocks $\sigma_1 \epsilon_k^{i,N}$, and heterogeneous default exposures $f_i(D_k^N) \in [\alpha_i, 1-\epsilon]$:

1. **Exact Moment & Tail Integrals for the Pareto-Edge Density ($a > 4$):**
   On support $|x| \ge x_0 = \sqrt{(a-2)/a}$, the symmetric density $g_a(x) = \frac{(a-2)^{a/2}}{2 a^{(a-2)/2} |x|^{a+1}}$ yields in closed exact arithmetic:
   - Total normalization $\int_{|x|\ge x_0} g_a(x)\,\d x = 1$, mean $0$, unit variance $\int x^2 g_a(x)\,\d x = 1$;
   - Finite fourth moment $\mathbb{E}[X^4] = \frac{(a-2)^2}{a(a-4)} < \infty$ specifically requiring $a > 4$;
   - Exact regular variation lower tail $\overline{F}_-(y) = \frac{(a-2)^{a/2}}{2 a^{a/2} |y|^a}$ (`eq:tail-uniform`, $\overline{F}_-(cz)/\overline{F}_-(z) = c^{-a}$).

2. **Three-Regime Critical Aggregate Default Trichotomy (`thm.scalingdefaultrisk`):**
   Setting $p_N^\ast = \overline{F}_-(\Delta_N^{-1/2})$ and $\kappa_N = \frac{N}{\Delta_N} p_N^\ast \sim N \Delta_N^{a/2 - 1} L(\Delta_N^{-1/2})$ splits limits cleanly at $\Delta_N = N^{-2/(a-2)}$:
   - $\kappa_N \to 0$: vanishing defaults (continuous McKean–Vlasov SPDE);
   - $\kappa_N \to \kappa \in (0, \infty)$: critical SPDE with emergent common counting jumps $dJ_t$ of intensity $\lambda_t = \kappa \langle \mu_{t-}, \sigma_1^a(\cdot, \mu_{t-})\rangle$;
   - $\kappa_N \to +\infty$: systemic collapse ($\mu_t = \delta_0$).

3. **Default Cascade Map & Volatility-Correlation Bound:**
   Heterogeneous pushforward $\mathcal{T}(x, u) = ((1-u)x, u)$ with $0 < \alpha_i \le f_i(d) \le 1 - \epsilon$ preserves strict positivity $(1-u)x \ge \epsilon x > 0$, while common-shock correlation $\rho_k^2 = \frac{\sigma_0^2}{\sigma_0^2 + \sigma_1^2} \in [0, 1]$ decomposes total return variance as $\sigma^2 \rho_k^2 + \sigma^2 (1 - \rho_k^2) = \sigma_0^2 + \sigma_1^2$.
