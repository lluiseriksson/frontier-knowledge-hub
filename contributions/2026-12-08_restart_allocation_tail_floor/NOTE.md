# Minimax Restart Allocation Across Instances: Tail Shape & Value of Knowing the Optimum (Cycle #1487)

- **Source paper:** `arXiv:2612.07517` (*Allocating Restarts Across Instances: Tail Shape and the Value of Knowing the Optimum*, Jinhyung Bae)
- **Verification suite:** [verify_restart_allocation_tail_floor.py](verify_restart_allocation_tail_floor.py) (exact `fractions.Fraction` Karamata ratios, Cauchy-Schwarz split, Uniform/Exp minimax ratios, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [RestartAllocationTailFloor.lean](lean/RestartAllocationTailFloor.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

For $N$ independent restartable instances with unknown floors $L_i$, known scales $a_i > 0$, tail law $F(x) \sim c x^\beta$ ($\beta > 0$), and expected total draw budget $\frac{1}{N}\sum_{i=1}^N \mathbb{E}[T_i] \le u$:

1. **Exact Known-Floor Formula & Two-Channel No-Information Ceiling (`fl:thm:ceiling`, `fl:prop:known`):**
   With one-draw reservation improvement $r(g) = \int_0^g F(x/a)\,\d x = q(g)(g - m(g))$, the exact known-floor benchmark satisfies $V_{\mathrm{K}}(u) = m(t_u)$ where $q(t_u) = 1/u$, yielding $\frac{m(t)}{t} \to \frac{\beta}{\beta+1}$ as $t \to 0$. Any floor-free adaptive rule satisfies $V_{\mathrm{U}}(u) = \Phi(u) = \inf\{\frac{1}{N}\sum_i \varphi_i(u_i) : \sum u_i \le Nu\}$, splitting total gain over uniform allocation into heterogeneity and realization factors $(1 - G_{\mathrm{het}})(1 - \bar{E}) \le 1 - G^\ast \le (1 - G_{\mathrm{het}})(1 - E_{\mathrm{lo}})$ with power exponent $p = \frac{\beta}{\beta+1}$.

2. **Exact Closed-Form Exponential ($\beta=1$) vs. Uniform Gaps (`fl:prop:exp`, `fl:rem:exp-meaning`):**
   - For $\mathrm{Exp}(1)$ heterogeneous scales $a_i$, convex optimization gives $\min_{\sum u_i \le Nu} \frac{1}{N}\sum_i \frac{a_i}{u_i} = \frac{(\sum \sqrt{a_i})^2}{N^2 u}$ (attained at $u_i \propto \sqrt{a_i}$). At equal scales $a_i = a$, $V_{\mathrm{U}}(u) = V_{\mathrm{unif}}(u) = \frac{a}{u}$ whereas $V_{\mathrm{K}}(u) \sim \frac{a}{2u}$ (exact factor $2$ price of unknown floor).
   - For $\mathrm{Uniform}(0, a)$ ($\beta=1$), $V_{\mathrm{U}}(u) = \frac{2a}{3u}$ vs $V_{\mathrm{K}}(u) = \frac{a}{2u}$, giving exact ratio $V_{\mathrm{U}} / V_{\mathrm{K}} = \frac{4}{3}$ while $V_{\mathrm{unif}}(u) = \frac{a}{u+1}$.

3. **Lagrangian Price Decoupling & Exponent Misspecification Tolerance:**
   Price decoupling $C \ge \frac{1}{N}\sum_i \mathbb{E}[g_{i,T_i} + \lambda T_i] - \lambda u$ yields exact dual bounds $V_{\mathrm{K}}(u) \ge \sup_{\lambda>0}\{v_{\mathrm{K}}(\lambda) - \lambda u\}$, while lognormal heterogeneity retention under wrong tail exponent $\beta'$ satisfies $1 - \bigl(\frac{\beta' - \beta}{\beta(\beta'+1)}\bigr)^2 \ge 0.92$ across $\beta' \in [0.75, 3]$ at $\beta = 1.5$.
