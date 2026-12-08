# arXiv:2612.09215 — Residual Modular Anomalies and Formal Quantum Boundary Reduction in Affine and Contact Jacobi Sigma Models

- **Author:** Ion V. Vancea
- **arXiv:** `2612.09215`
- **Contribution ID:** `2026-12-08_jacobi_sigma_modular_anomaly`

## Formalized Results
Exact zero-float rational/symbolic Poisson & Lie-algebra verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Positive poissonization $\Pi = \partial_y \wedge R$ (`eq:zero-classical-lift`) of zero-bivector Jacobi brackets $\{f, g\}_J = f R(g) - g R(f)$: exact verification of $\mathcal L_Z \Pi = -\Pi$, Lie algebra $\mathfrak g_C = \mathbb R H \ltimes_C \mathbb R^d$ Jacobi closure, off-shell BRST nilpotency $s^2 = 0$ (`eq:BF-affine-BRST`), and odd cotangent classical master equation $\frac{1}{2}(S_Q, S_Q) = 0$ (`eq:BF-cotangent-CME`).
2. Residual BV modular anomaly theorem (`eq:genres-character`, `eq:genres-divergence`, `eq:genres-relative`): exact verification that $\vartheta(T_I) = f_{IJ}{}^J$ satisfies $d_{\mathrm{CE}}\vartheta = 0$ ($\vartheta(H) = \operatorname{tr} C$), absolute cohomology ring gives Berezin divergence $\Delta S_K = (b_0 - b_1 + b_2)\vartheta(c) = \chi(\Sigma)\vartheta(c)$, whereas relative connection complex ($H^0(\Sigma, \partial\Sigma) = 0$) kills constant ghost $c$ giving $\Delta S_{K_{\mathrm{rel}}} = 0$.
3. Nonzero linear Jacobi pair $\pi = u\partial_u \wedge \partial_v, R = u\partial_u$ (`Sec. 1` / `nonzero`): exact differential-operator verification of Jacobi identity $[\pi, \pi]_S = 2 R \wedge \pi$ and $[\pi, R]_S = 0$, alongside contact Jacobi unimodular separation.
4. Change of target density $\rho' = e^h \rho_0$ modular shift $X_{\rho'}(F) = X_{\rho_0}(F) + \{h, F\}$ (`eq:change-density`) obstructing global removal across the invariant singular background locus $x = 0$.
