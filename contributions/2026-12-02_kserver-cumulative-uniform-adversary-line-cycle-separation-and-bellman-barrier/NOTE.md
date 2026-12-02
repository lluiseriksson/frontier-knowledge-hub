# Optimal Uniform-Count Randomized Adversary, Continuous Line–Cycle Separation, and Floating-Phase Barrier for Time-Optimal $k$-Server on the Line

**Target preprint:** Hannah Schwede, *Logarithmic Bounds for the Time-Optimal $k$-Server Problem on the Line with Cumulative Requests* ([arXiv:2611.40928](https://arxiv.org/abs/2611.40928)).
**Author:** Lluis Eriksson (`editor@airr.science`).
**Verification:** Pure-$\mathbb{Q}$ stdlib Python verifier ([`verify_kserver_cumulative_sharp.py`](src/verify_kserver_cumulative_sharp.py), AST `0/0/0`) and zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization ([`KServerCumulativeSharp.lean`](lean/KServerCumulativeSharp.lean), `7/7` theorems, `0 sorry`, `0 warnings`).

---

## 1. Executive Summary

Schwede ([arXiv:2611.40928](https://arxiv.org/abs/2611.40928), Table 1 & Section 6) established $\Theta(\log k)$ deterministic and randomized competitive ratios for the time-optimal $k$-server problem on the line with cumulative requests, proving a tight $\frac{\mu_\alpha}{\alpha}\ln k + O(1)$ deterministic bound for fixed $\alpha$ and a tight $1 + H(k-1)$ bound on the continuous cycle, while leaving two explicit open problems: (i) closing the factor-$2$ deterministic gap on the line for $k \le 2\alpha + 1$ ($1 + H(k-1)$ vs $2 H(k-1) + 4$), and (ii) narrowing the gap between randomized lower bounds ($\frac{2\alpha-1}{4\alpha}\ln k$ in Phase 1) and deterministic bounds.

We establish three sharp breakthroughs:

1. **Exact Minimax Distribution Theorem & $2\times$–$4.57\times$ Randomized Phase 1 Upgrade:**
   Schwede's randomized Phase 1 adversary (Algorithm 3 & Lemma 10) requests a uniformly random $p \in M_\alpha$ a deterministic $q = \lceil 2b/m \rceil$ times ($m = |M_\alpha| = 2\alpha + 1$), invoking Markov's inequality for $\Pr[\text{move}] \ge 1/2$ and obtaining $\frac{2\alpha - 1}{4\alpha}\ln k - O(1)$.
   - **Minimax Distribution Theorem:** Over **all** nonnegative random variables $Q$ with convex decreasing survival function $G(s) = \Pr[Q > s]$, tangent-line comparison + AM–GM gives $\int_0^\infty G(s)\,ds \ge \frac{(G(1)+\lambda)^2}{2\lambda} \ge 2 G(1)$, proving $\frac{\inf_{\mathbb{E}[S] \le 1}\Pr[Q > S]}{\mathbb{E}[Q]} \le \frac{1}{2}$ with **unique** attainment at $Q \sim \mathrm{Unif}[0, 2]$ (strictly doubling Markov's $1/4$ and beating exponential $1/e \approx 0.3679$ by $e/2$).
   - **Discrete Yao Upgrade:** Sampling $p \sim U(M_\alpha)$ and $Q \sim \mathrm{Unif}\{1, \dots, 2r\}$ ($r = \lceil b/m \rceil$) guarantees $\Pr[\text{move}] \ge \frac{1}{2}$ unconditionally while halving the expected round length, yielding via Wald's identity on $\ln b$:
     $$\frac{\mathbb{E}[\cost(I, R)]}{\alpha} \ge \frac{1}{2\alpha D(2\alpha + 1)} \ln k - O_\alpha(1) > 1 \cdot \ln k - O_\alpha(1) \qquad \forall \alpha \ge 1,$$
     where $D(m) := 1 + (\frac{m}{2} - 1)\ln(1 - \frac{2}{m})$. This beats Schwede's randomized Phase 1 lower bound by **`4.437×`** at $\alpha = 1$ ($1.1094 \ln k$ vs $0.25 \ln k$; **`4.575×`** at $c = 7/4 \implies 1.1438 \ln k$), **`2.851×`** at $\alpha = 2$, and **`> 2.000×`** for every $\alpha \ge 1$, cutting the fixed-$\alpha$ randomized-vs-deterministic gap in half (from $4\times$ to $2\times$ as $\alpha \to \infty$).

2. **Exact Continuous Line–Cycle Separation at $k = 4$ ($V_3^* = 2 > \frac{11}{6} = H(3)$) and $k = 5$ ($V_4^* \ge \frac{9}{4} > \frac{25}{12} = H(4)$):**
   Schwede conjectured that the factor-$2$ gap stems from the two endpoints of the line, showing the continuous cycle has exact deterministic competitive ratio $1 + H(k - 1)$. Using the exact $1$-Lipschitzness of the minimax value function $V_f$ in $\ell_\infty$:
   - At $k = 3$ ($f = 2$): $V_2^* = \frac{3}{2} = H(2)$ (matching the cycle, uniquely at $(-1/2, +1/2)$).
   - At $k = 4$ ($f = 3$): a **two-request** ($r \in \{-1, +1\}$) proof establishes $V_3(x_1, x_2, x_3) \ge 2 + |x_2| \ge 2$ for every $-1 \le x_1 \le x_2 \le x_3 \le 1$, matched identically by the **asymmetric** configuration $(-1, 0, +1/2)$ ($V_3(-1, 0, +1/2) = 2$). Thus the exact continuous-line deterministic ratio at $k = 4$ is $1 + 2 = 3 > \frac{17}{6} = 1 + H(3)$, proving rigorous separation from the cycle!
   - At $k = 5$ ($f = 4$): substituting $V_3(y_1, y_2, y_3) \ge 2 + |y_2|$ yields $V_4(x_1, x_2, x_3, x_4) \ge \frac{9}{4} > \frac{25}{12} = H(4)$ (competitive ratio $\ge \frac{13}{4} > \frac{37}{12}$).

3. **Exact Floating-Phase Even-Grid Barrier ($C^* = 2$):**
   Even if an online algorithm relaxes Schwede's pinned symmetric midpoints to an evenly spaced grid with arbitrary adaptive floating phase $\theta \in [0, 1]$ ($x_t = -1 + \frac{2}{f}(t - 1 + \theta)$) and chooses the optimal new phase $\theta' \in [0, 1]$ at every step, the exact Bellman potential $V(\theta) = |2\theta - 1|$ satisfies
   $$\max_{t^* \in \{\mathrm{L}, \mathrm{M}, \mathrm{R}\}} \min_{\theta' \in [0, 1]} \bigl[\mathrm{step}(\theta, t^*, \theta') + V(\theta')\bigr] = 2 + V(\theta) \qquad \forall \theta \in [0, 1].$$
   Hence **no** evenly-spaced-grid algorithm (even with floating phase) can beat leading constant $2$ on the line — breaking $2 H(k-1)$ necessarily requires non-uniform (asymmetric) server placements such as $(-1, 0, +1/2)$.

---

## 2. Lean 4.36.0 Formalization & Python Verification Summary

- **`KServerCumulativeSharp.lean`** (`7/7` theorems, `0 Classical.choice`, `0 sorry`, `0 warnings`):
  - `minimax_uniform_amgm_bound`, `discrete_uniform_round_prob_half`, `v2_exact_lower_bound`, `v3_line_cycle_separation`, `v3_asymmetric_upper_bound`, `v4_line_cycle_separation`, `floating_phase_bellman_barrier`.
- **`verify_kserver_cumulative_sharp.py`** (`AST 0/0/0`, pure $\mathbb{Q}$, `OVERALL: ALL PASS`):
  - Certifies $2\times$–$4.575\times$ randomized Phase 1 lower bounds across $\alpha \in \{1, 2, 3, 5, 10, 50, 1000\}$ and finite-$b$ discrete rounds, exact DP on $[0..12]$ ($V_1^*=6, V_2^*=9, V_3^*=12$), exact rational grid verification of $V_3 \ge 2 + |x_2|$, $V_4 \ge 9/4$, $(-1,0,1/2)$ upper bound $\le 2$, and exact Bellman barrier $C^* = 2$.
