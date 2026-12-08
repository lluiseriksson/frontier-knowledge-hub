# arXiv:2612.06433 — The One Half Threshold for Local Additivity of Rényi Output Entropy

- **Authors:** Sirui Yang, Gilad Gour
- **arXiv:** `2612.06433`
- **Contribution ID:** `2026-12-08_renyi_one_half_local_additivity`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact algebraic spectral divided-difference identities (`eq:mp`, `eq:ge`, `eq:coincident`):
   - $g_p(s, u) - e_p(s, u) = m_p(s, u)$ and $g_p(s, u) + e_p(s, u) = a_p(s, u)$
   - Coincident Hessian limit $m_p(s, s) = (p - 1) s^{p-2}$ (vanishing and changing sign cleanly at $p = 1$, i.e. $\alpha = p/2 = 1/2$).
2. Exact $M_3(\mathbb C)$ two-dimensional Stinespring counterexample (`thm:counter`) evaluated cleanly on exact rational power trajectories ($p = 2\alpha \in \{1/3, 1/2, 2/3\}$, $t = u^k \in (0, 1)$):
   - Orthogonality $\langle X_0, Y \rangle = 0$ and phase-cancellation choice $r = e_p(1, t)/e_p(t, t) \implies C_{X_0}(Y) = 0$
   - Strictly positive projective factor Hessian $N A_{X_0}(Y) - q > 0$ at small $t$
   - Strictly negative tensor-square second variation $L$ and $N^2 L - q^2 < 0$ dominated by $\frac{1}{2} m_p(t, t) = \frac{p-1}{2} t^{p-2} < 0$.
3. Optimal square-matrix dimension threshold ($M_2(\mathbb C)$ impossibility at $0 < p < 2$, `prop:counter-size`) and phase separation $|y_{ij}y_{ji}| = |w_{ij}|^2 - |z_{ij}|^2$.
