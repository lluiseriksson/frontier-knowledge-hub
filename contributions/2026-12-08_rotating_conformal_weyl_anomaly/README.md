# Cycle #2005 — Rotating Conformal Boundary Weyl Anomaly & Kerr Shifts (`arXiv:2612.11659`)

- **Paper:** Damián A. Galante, Robert C. Myers, Bruno Sivilotti, *Rotating conformal boundaries in gravity: locality and vanishing Weyl anomalies*, [`arXiv:2612.11659`](https://arxiv.org/abs/2612.11659) (`hep-th`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_rotating_conformal_weyl_anomaly.py`](./verify_rotating_conformal_weyl_anomaly.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/RotatingConformalWeylAnomaly.lean`](./lean/RotatingConformalWeylAnomaly.lean)

## Verified Core Results
1. **Rotating AdS Partition Anomaly Shift (`eq:shift`):** With angular velocities $\omega_i^2 < 1$ and causal denominators $x_i = 1 - \omega_i^2 \in (0, 1]$, the Casimir–Weyl anomaly difference $\ln Z - \ln Z^{\mathrm{rot}} = \frac{a\,\tilde{\beta}}{12}\frac{(x_1 - x_2)^2}{x_1 x_2}$ vanishes identically along the equal-rotation diagonal $\omega_1 = \pm\omega_2$ ($x_1 = x_2$) and is strictly nonnegative for $a, \tilde\beta > 0$.
2. **Causal Margin & Binomial Partition Polynomial Positivity (`eq:lnZ`):** Exact factorization $1 - \omega^2 = (1 - \omega)(1 + \omega) > 0$ on $(-1, 1)$ and positive free-energy denominator bounds $x_1 x_2 \tilde{\beta}^3 > 0$.
