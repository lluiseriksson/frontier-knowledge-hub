# arXiv:2612.08484 — Directional Quantum Steering Harvesting Near a BTZ Black Hole

- **Authors:** Xiaobao Liu, Wentao Liu, Shu-Min Wu
- **arXiv:** `2612.08484`
- **Contribution ID:** `2026-12-08_btz-nonidentical-steering-harvesting-08484`

## Formalized Results
Exact zero-float rational and quadratic-field $\mathbb Q(\sqrt 3)$ verification plus 20 constructive `Init`-only Lean 4.36.0 theorems covering:
1. BTZ static proper-distance redshift hierarchy $\gamma_D = (r_h/\ell)\sinh(d_D/\ell)$ (`eq:gammaB`) and local KMS temperature ordering $T_A = T_H/\gamma_A > T_B = T_H/\gamma_B$ for $d_B = d_A + d_{AB} > d_A > 0$.
2. Exact auxiliary-state X-matrix trace & diagonal positivity of $\varsigma_{AB}$ (`eq:varsigmaABmatrix`, `eq:eg`) in $\mathbb Q(\sqrt 3)$: $\operatorname{Tr}(\varsigma_{AB}^X) = 1$ with exact coefficient decomposition $e = \frac{3-\sqrt 3}{6}(\rho_{11}+\rho_{22})$, $g = \frac{3-\sqrt 3}{6}(\rho_{33}+\rho_{44})$.
3. Exact algebraic reduction from the general X-state formulas (`eq:Qabc`) to the perturbative BTZ detector thresholds (`eq:SBA-IV`, `eq:SAB-IV`):
   - $Q_a - Q_b = \frac{1+\sqrt 3}{2}P_A P_B + \frac{1}{2}P_A(1-P_A)$, $Q_c - Q_b = \frac{1-\sqrt 3}{2}P_A P_B + \frac{1}{2}P_A(1-P_A)$
   - $Q_a + Q_b = \frac{1+\sqrt 3}{2}P_A P_B + \frac{1}{2}P_B(1-P_B)$, $Q_c + Q_b = \frac{1-\sqrt 3}{2}P_A P_B + \frac{1}{2}P_B(1-P_B)$.
4. Exact directional asymmetry gap $2Q_b = \frac{1}{2}(P_B - P_A)(1 - P_A - P_B)$, certifying $S^{A\to B} \ge S^{B\to A}$ whenever $P_B < P_A$ and $P_A + P_B < 1$, plus BTZ image-term $\sigma_{\epsilon,n}$ ordering and non-identical frequency shift $\beta, \beta_{\cal M}$ (`eq:Cparameters`, `eq:Xparameters`).
