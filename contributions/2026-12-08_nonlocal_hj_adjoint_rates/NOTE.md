# arXiv:2612.09142 — Vanishing Viscosity Rates via the Nonlinear Adjoint Method

- **Authors:** Ortenilton Filho, Edgard A. Pimentel, Ercília Sousa
- **arXiv:** `2612.09142`
- **Contribution ID:** `2026-12-08_nonlocal_hj_adjoint_rates`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Nonlocal carré du champ / Bochner identity without kernel symmetry (`def_gamma`, `lem_bochner`): verifying $\Gamma(u, v)(x) = \frac{1}{2}[\mathcal L(uv) - v\mathcal Lu - u\mathcal Lv](x) = \frac{1}{2}\sum_{z \ne 0}(u(x+z)-u(x))(v(x+z)-v(x))K(z)$ and $D_h u \cdot \mathcal L(D_h u) = \mathcal L(\frac{1}{2}|D_h u|^2) - \mathscr D[u]$ identically on periodic grid functions for nonsymmetric kernels $K(z) = 1 + \sigma \cdot \theta_z \ge 0$ ($|\sigma| \le 1$).
2. Exact critical integrability exponent threshold `thm_main2`: $p_s = \frac{1}{2s - 1} \in (1, \infty)$ for fractional order $s \in (1/2, 1)$, verifying the $L^p$ rate law $\min\{1, \frac{p+1}{2sp}\}$ matches $1$ below $p_s$, crosses over continuously at $p = p_s$ (with $|\ln\varepsilon|^{1/p_s}$ log correction), and reduces to Evans/CGM local exponent $\frac{1}{2} + \frac{1}{2p}$ as $s \to 1$.
3. Pointwise Young interpolation exponent balance (`prop_interp`): verifying $\frac{1-s}{1+s} + \frac{s}{1+s} = 1$, $\frac{1-s}{s} + \frac{2s-1}{s} = 1$, and fractional gain over direct interpolation $\frac{p+1}{2sp} > \frac{2s+p-1}{2sp}$ throughout $1 < p < \infty, s < 1$.
4. Discrete mild adjoint backward duality (`lem_rho`, `eq_dualityformula`): preserving $\rho \ge 0$, unit mass $\sum \rho = 1$, and duality integration identity over exact rationals.
