# Sharp Staggered-Walk $9/4$ Barrier for Greedy Binary Search Trees (Resolving the Section 7 Open Problem of arXiv:2612.00368)

- **Target Paper:** Moshe Lewenstein, *"A $9/4$ Lower Bound for Greedy Binary Search Trees"*, `arXiv:2612.00368` (December 2026), Section 7 & Appendix B.
- **Contribution ID:** `#232` (`Sweep #253`, `OPP-2026-12-02-278`)
- **Verification Artifacts:**
  - Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ Python verifier: `src/verify_staggered_walk_nine_fourths_barrier.py` (`OVERALL: ALL PASS`, SHA-256 `b655effbe87280c8bd3c27d565b9c393d9f9e605facfc5a652825713612080fd`).
  - Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization: `lean/StaggeredWalkNineFourthsBarrier.lean` (`22/22` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## 1. The Open Problem (Section 7 of `arXiv:2612.00368`)

Lewenstein constructs recursive substitutions of the full staggered sweep $W_r = b_0 \cdots b_{r-1} a_{r-1} \cdots a_0$ to prove that Geometric Greedy / GreedyFuture has competitive ratio, deletion-monotonicity constant, and reversal factor at least $9/4$. For a general outer period of length $m$ with Greedy cost $\bar G$, optimal cost $\bar C$, and $L < m$ eligible leaf visits, recursive substitution achieves limiting ratio $(\bar G - L)/(\bar C - L)$, which exceeds $9/4$ iff
$$4\bar G - 9\bar C + 5L > 0.$$
For a general **staggered walk** on cells $0, 1, \dots, r-1$ (permitted steps $b_i \to \{b_{i+1}, a_i\}$, $a_i \to \{a_{i-1}, b_i\}$) with $H$ cell-moves, $T = (m - H)/2$ turn-pairs, and $e$ moves entering extreme cells, Proposition B.1 of `arXiv:2612.00368` proves
$$\bar G \le 5H + 3(m - H) - e = 5H + 6T - e, \qquad \bar C \ge H + \tfrac{3}{2} m = \tfrac{5}{2} H + 3T, \qquad L \le \tfrac{m}{2},$$
which yields
$$4\bar G - 9\bar C + 5L \le 5\bigl(L - \tfrac{m}{2}\bigr) + 2T - 4e \le 2T - 4e.$$
Because $2T - 4e$ becomes positive already at $e = 2, T = 5$ ($2T - 4e = +2$), Section 7 of `arXiv:2612.00368` explicitly leaves open whether a general staggered walk can make $4\bar G - 9\bar C + 5L > 0$ and thereby beat $9/4$.

## 2. Main Results (Complete Negative Resolution)

We resolve this open problem completely in the negative by proving a constructive **Turn-Shielding Theorem** for Geometric Greedy BSTs and exact boundary-degree accounting:

1. **Constructive Turn-Shielding Theorem (`Theorems 1–10` in Lean):**
   - For any interior right-turn $b_i \to a_i$ ($i < r - 1$), no staggered step can jump from strictly $< b_i$ to strictly $> b_i$. Hence every request strictly between that visit $u$ to $b_i$ and the cyclically next visit $\mathrm{next}(u)$ to $b_i$ lies strictly to the left of $b_i$.
   - Immediately after $u$, every key $z > b_i$ satisfies $h(z) \le h(b_i)$. By induction on Geometric Greedy steps for requests $x < b_i$, no key $z > b_i$ is ever touched and the invariant $h(z) \le h(b_i)$ persists until $\mathrm{next}(u)$.
   - Consequently, at $\mathrm{next}(u)$, the right scan from $b_i$ touches **zero** keys $z > b_i$, saving at least $1$ touch on the interval $(b_i, a_{i+1}]$ compared to Lewenstein's per-row bound (`5` for a move, `3` for a turn). Because $u \mapsto \mathrm{next}(u)$ is a bijection on visits to $b_i$, the $t^{\mathrm{R}}_{\mathrm{int}}$ interior right-turns yield $t^{\mathrm{R}}_{\mathrm{int}}$ distinct saved $b_i$-rows ($i < r - 1$).
   - Symmetrically, the $t^{\mathrm{L}}_{\mathrm{int}}$ interior left-turns $a_i \to b_i$ ($i > 0$) yield $t^{\mathrm{L}}_{\mathrm{int}}$ distinct saved $a_i$-rows ($i > 0$).
   - Additionally, every extreme left-turn $a_{r-1} \to b_{r-1}$ ($t^{\mathrm{L}}_{r-1}$ rows) and extreme right-turn $b_0 \to a_0$ ($t^{\mathrm{R}}_0$ rows) touches zero exterior keys, saving $1$ touch each relative to Lewenstein's turn bound of $3$ (and disjoint from the $e = e_+ + e_-$ extreme moves already deducted).

2. **Exact Boundary-Degree & Sharpened Greedy Bound (`Theorem 11` in Lean):**
   At the extreme cells, arrival/departure balance gives $t^{\mathrm{R}}_{r-1} = e_+ + t^{\mathrm{L}}_{r-1}$ and $t^{\mathrm{L}}_0 = e_- + t^{\mathrm{R}}_0$. Summing all four disjoint saving families yields
   $$(t^{\mathrm{R}}_{\mathrm{int}} + t^{\mathrm{L}}_{r-1}) + (t^{\mathrm{L}}_{\mathrm{int}} + t^{\mathrm{R}}_0) = (T - e_+) + (T - e_-) = 2T - e \ge 0,$$
   sharpening Proposition B.1 unconditionally to
   $$\bar G \le (5H + 6T - e) - (2T - e) = \mathbf{5H + 4T = 3H + 2m}.$$

3. **Universal Sharp $-6T$ Barrier (`Theorems 12–17` in Lean):**
   Combining $\bar G \le 5H + 4T$ with $\bar C \ge \frac{5}{2}H + 3T$ and $L \le \frac{m}{2} = \frac{H}{2} + T$:
   - **Unsubstituted excess (strictly improving Proposition B.1 whenever $2T > e$):**
     $$\bar G - 2\bar C \le -2T \le -e \le -2.$$
   - **Exact $9/4$ substitution barrier (for ALL $r \ge 1$, including 1-cell walks):**
     $$4\bar G - 9\bar C + 5L \le 5\bigl(L - \tfrac{m}{2}\bigr) - 6T \le \mathbf{-6T \le -6 < 0},$$
     $$\frac{\bar G - L}{\bar C - L} \le \frac{9}{4} - \frac{3T}{2(\bar C - L)} < \frac{9}{4}.$$
   - At Lewenstein's cited witness $(e = 2, T = 5)$, our bound gives $-6T = -30 < 0$ versus Lewenstein's $+2$ (a $32$-unit improvement).
   - **Exact sharpness:** Every $k$-fold full sweep $W_r^k$ ($r \ge 2, k \ge 1$) attains exact equality $\bar G = 5H + 4T$, $\bar G - 2\bar C = -2T$, and $4\bar G - 9\bar C + 5L = -6T$.
   - **Heterogeneous recursion:** Any finite composition tree of arbitrary staggered-walk internal nodes and 1-key terminal leaves satisfies $4G_{\mathrm{tot}} + 6\sum_{v} T_v + 5N_{\mathrm{leaf}} \le 9C_{\mathrm{tot}}$, strictly below $9/4$.

4. **Independent Exact Verification of Core `arXiv:2612.00368` Bounds (`Theorems 18–22` in Lean):**
   Independently verified in exact $\mathbb{Z}/\mathbb{Q}$ Python and Lean 4.36.0: cell-wise flow balance $2L \le m$, bitonic optimum recurrence $Q_{k+2} = Q_k + 5$, Theorem 1.1 recursive means $(g_d, c_d)$ and strict deficit $4g_d < 9c_d$, prefix bounds $|P_d| < 6(2r)^d$ and $|R_d| < 3(2r)^d$, and Proposition C.2's minimal witness (`47` stored keys, `21` requested keys, unique optimal multiset `{(3,0),(4,1),(5,1),(5,1)}` with surplus $1/30$ over ratio $2$, plus the exact universal child density bound $70 v \le 3 w$ attaining equality at $(j,p)=(5,1)$).

## 3. Empirical & Formal Audit Summary

- **Python zero-float audit (`python -W error`):**
  - `44/44` $k$-fold sweeps $W_r^k$ ($r \in [2..12], k \in [1..4]$): exact equality $\bar G = 5H + 4T$ and $4\bar G - 9\bar C + 5L = -6T$.
  - `8` structured non-sweep walks (including $e=2, T=5$ multi-cell zigzags) + `120` random staggered walks across $r \in [1..6]$ with arbitrary spacers & initial trees: `2218` intermediate shielding-step checks + `931` zero-touch shield verifications, `0` violations.
  - Exhaustive exact-$\mathbb{Q}$ DFS of Proposition C.2 (`n <= 47`): confirmed unique witness `{(3,0),(4,1),(5,1),(5,1)}` (`n=47, K=21`, excess `1/30`) and `{(4,1)^4}` (`n=46, K=20`, exact ratio `2`).
- **Lean 4.36.0 (`-DwarningAsError=true`):** `22/22` theorems, `LEAN_EXIT=0` (`5.42s`), `0 sorry`, `0 warnings`, `0 Classical.choice` (`[propext, Quot.sound]` only across all 22 `#print axioms` checks).
