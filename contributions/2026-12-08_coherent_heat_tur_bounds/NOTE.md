# Cycle #1461 — Thermodynamic Uncertainty Relations for Heat Currents in Coherent Conductors

- **Source:** [arXiv:2612.07836](https://arxiv.org/abs/2612.07836) (`cond-mat.mes-hall`, `arxiv_v1.tex`)
- **Authors:** Matteo Acciai, Nahual Sobrino (ICTP, Trieste)
- **Domain:** Quantum Thermodynamics / Landauer–Büttiker Scattering & Uncertainty Bounds

## Core Exact Theorems Verified
1. **Energy-Resolved Transport Positivity (Eq. 9–17):** Setting $x_{\alpha\beta} = (a_\beta - a_\alpha)/2$ and $u_{\alpha\beta} = (a_\alpha + a_\beta)/2$, positive heat integrand $(E - \mu_\alpha) g_I^{\alpha\beta} > 0$ on $\mathcal{P}_{\alpha\beta}$ implies $x_{\alpha\beta}(u_{\alpha\beta} - x_{\alpha\beta}) > 0 \iff |u_{\alpha\beta}| > |x_{\alpha\beta}|$ (useful/accelerator sectors).
2. **Single-Energy Envelope Bound (Eq. 21–24):** On $|u| \ge |x|$, $y(x,u) = g_{S,\mathrm{th}}(x,u)/|g_I(x,u)|$ satisfies
   $$y(x,u) \ge y_{\mathrm{EF}}^{\min}(|x|) = \frac{1 + \cosh^2 x}{\sinh(2|x|)},$$
   whose global minimum over $z > 0$ of $z\,y_{\mathrm{EF}}^{\min}(z)$ is $c_\star \simeq 0.9322$ (attained at $z_\star \approx 1.0051$), bounding quantum violations of the classical TUR below $7\%$.
3. **Multiterminal TRS Heat-Current TUR (Eq. 34):** Using Cauchy–Schwarz over $\mathcal{P}_{\alpha\beta}$, $S_{Q_\alpha} \ge S_{Q_\alpha}^{\mathrm{th}}$, and the TRS entropy decomposition $\sigma \ge 2 A_\alpha$, every heat-emitting reservoir ($Q_\alpha > 0$) satisfies $\mathcal{R}_\alpha \equiv \frac{S_{Q_\alpha} \sigma}{2 Q_\alpha^2} \ge c_\star$.
4. **Broken TRS & Refrigerator/Heat-Engine Dichotomy (Eq. 45–50):** Without TRS, unitarity sum rules force $\Lambda_\alpha \ge 1$ and yield the decreasing sequence $c_\star \ge c_M(\Lambda_\alpha) \ge c(\infty) \simeq 0.344$ ($c_3 \simeq 0.628, c_4 \simeq 0.530$). In two-terminal machines, the hot terminal of a refrigerator still obeys $\mathcal{R}_H \ge c_\star$, whereas the cold terminal of a heat engine admits vanishing $\mathcal{R}_C \to 0$.
