# arXiv:2612.06342 — Large Initial Gaps in Weakly Convex Optimization

- **Authors:** Kang Liu, Quanen Wu
- **arXiv:** `2612.06342`
- **Contribution ID:** `2026-12-08_weakly_convex_large_gap_complexity`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact base function & nested connecting family parameters (`lem:base`, `prop:parameters`): $N \ge 120$, $m = \lfloor N/12\rfloor$, $a = 1/(8N^2)$, $R_0 = 2m/N$, $\gamma = 1/8$, $\kappa = 1/20$, $b = \gamma^2/(2\kappa) = 5/32$, proving $3/4 + \kappa = 4/5$-weak convexity, Lipschitz $< 1/2 + \gamma + 1/4 = 7/8$, and exact gap $F_K(0) - \inf F_K = K - 1 + R_0 + h_0$.
2. Exact nested connecting-vector norm orthogonality and Cauchy–Schwarz subgradient bound (`lem:nested`, `prop:subgradient`): disjoint increments $v_i - v_{i+1}$ obey $\|v_i - v_{i+1}\|^2 = r_i^2 - r_{i+1}^2$, witness vector $w$ obeys $\langle w, u_i\rangle = 1$ and $\|w\|^2 = S = 1 + \sum (r_i - r_{i+1})/(r_i + r_{i+1})$, yielding $\|\sum \lambda_i u_i\|^2 S \ge \tau^2$.
3. Exact Moreau envelope subgradient bounds and exponential-gap optimal round scaling $\Theta(\rho G^2 \Delta / \varepsilon^4)$ (`thm:high-dimensional`) across $G^2/\rho \le \Delta \le (G^2/\rho)\exp(c_1 G^2/\varepsilon^2)$.
4. Fixed-dimension deterministic two-trisection function-value box reduction invariant (`lem:box`): preserving $f(y) \ge f(x) - \omega \|y - x\|$ on $\partial B$ with margin $(G + \omega)\delta = \alpha s/6$ so $x' \in \operatorname{int} B'$ satisfies $\|\nabla \Phi(x)\| \le 2\omega + 2\rho\,\mathrm{diam}\,B$ at termination.
