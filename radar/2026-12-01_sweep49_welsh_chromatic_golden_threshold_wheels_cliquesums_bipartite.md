# Frontier Radar — Sweep #49 (2026-12-01): Zhang–Dong Problem 6 (`arXiv:2611.32465v1`) — Golden-Ratio Uniform Cycle Threshold $\varphi^2$, Generalized-Wheel $C_6 + K_8$ Phase Transition, Universal Apex-Join & 2-Sum Closure, $C_4$-Book Breakdown at $B_3(4)$, & Complete Bipartite $K_{2,m}$/$K_{3,m}$/$K_{4,m}$ Parity Dichotomy

- **Sweep ID:** #49 (`2026-12-01`)
- **Opportunity ID:** `OPP-2026-12-01-65` (Contribution #57)
- **Primary Source:** M. Q. Zhang & F. M. Dong, *A sharp form of Welsh's log-concavity inequality for chromatic polynomials*, [`arXiv:2611.32465v1`](https://arxiv.org/abs/2611.32465) (§5, Problem 6)
- **Prior Baseline Extended:** [LuminaBench / `chromatic-cycle-clique-bound`](https://github.com/LuminaBench/solved-conjectures/tree/main/solves/chromatic-cycle-clique-bound) (classified simple cycles $C_n$ alone)
- **Contribution Package:** [`contributions/2026-12-01_welsh-chromatic-golden-threshold-wheels-cliquesums-and-bipartite/NOTE.md`](../contributions/2026-12-01_welsh-chromatic-golden-threshold-wheels-cliquesums-and-bipartite/NOTE.md)

## Key Breakthroughs Verified

1. **Exact Golden-Ratio Uniform Cycle Threshold ($\varphi^2 = \frac{3+\sqrt{5}}{2}$):**
   $\Delta_{C_n}(x) > 0$ holds for **all** $n \ge 3$ and **all** real $x \ge \varphi^2 = \frac{3+\sqrt{5}}{2} \approx 2.61803399$, and $\varphi^2$ is sharp ($\sup_{n \ge 3} x_*(C_n) = \varphi^2$, with $x_*(C_{2k})$ strictly increasing to $\varphi^2$). Purely algebraic proof via $t^5 - (t-1)(t+1)^3 = (t^2 - t - 1)(t^3 - t - 1)$ on $[\varphi, 2]$ and a 3-line homogeneous recurrence on $[2, \infty)$.
2. **Universal Apex-Join Closure & Exact Complete Classification of Generalized Wheels $W_n^{(m)} = C_n + K_m$:**
   Exact universal identity $\Delta_{G+K_1}(x) = (x^2 - 1)\Delta_G(x-1) + P_G(x-1)^2$ proves unconditional apex-join closure. Complete classification of $W_n^{(m)} = C_n + K_m$ ($n \ge 3, m \ge 0$): passes Problem 6 **iff** ($n$ odd) $\lor$ ($n = 4$) $\lor$ ($n = 6 \land m \ge 8$). Sharp healing transition at $C_6 + K_8$ ($m \in \{0,\dots,7\}$ fail at $m + \frac{11}{5}$; $m = 8$ certified via 4-interval Bernstein on $H_8(u)$); all even $n \ge 8$ fail for all $m \ge 0$ at $m + \frac{17}{8}$.
3. **Unit-Disk Factor Theorem, 0-/1-/2-Sum Closure, & $C_4$-Book Breakdown at $B_3(4)$:**
   - Every real quadratic with roots in $|z| \le 1$ satisfies $\Delta_Q(t) \ge 1$ for $t \ge 2$.
   - Every odd cycle $C_{2k+1}$ and every odd $K_{2, 2k+1}$ satisfies 2-reduced Welsh log-concavity $\Delta_{P/(x(x-1))}(x) > 0$ for all $x \ge 2$, generating a vast non-chordal Problem-6 class closed under 0-/1-/2-sums and apex joins (including all 2-connected outerplanar graphs with odd bounded faces).
   - $C_4$ satisfies 1-reduced positivity ($(1-u)^2 + 4u^2 + 8u^3 + 3u^4 > 0$), but $C_4$-books $B_m(4)$ satisfy Problem 6 **iff** $m \in \{1, 2\}$ ($B_2(4)$ 2-interval Bernstein cert; $B_m(4)$ fails at $\frac{9}{4}$ for all $m \ge 3$), giving an 8-vertex minimal refutation of 2-sum closure.
4. **Complete Bipartite $K_{2,m}$ Classification & $K_{3,m}$/$K_{4,m}$ Parity Dichotomy:**
   - $K_{2,m}$ passes Problem 6 **iff** $m$ is odd $\lor$ $m \in \{2, 4\}$ ($K_{2,4}$ 1-line SOS / Bernstein; $K_{2, 2k}$ fails at $\frac{21}{10}$ for all $k \ge 3$).
   - $K_{3, 2k+1}$ fails for all $k \ge 1$ at $\frac{12}{5}$; $K_{3,4}$ passes globally (3-interval Bernstein cert); $K_{4,m}$ collapses across **both** parities via dual windows ($\frac{5}{2}$ for even $m \ge 4$, $\frac{16}{5}$ for odd $m \ge 5$).

## Verification Status

- **Lean 4.36.0 (`WelshChromaticExtensions.lean`):** 8/8 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `#print axioms` audited.
- **Python exact-$\mathbb{Z}/\mathbb{Q}$ (`verify_welsh_chromatic_extensions.py`):** `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: 10df11435c005e58`, `OVERALL: ALL PASS`.
