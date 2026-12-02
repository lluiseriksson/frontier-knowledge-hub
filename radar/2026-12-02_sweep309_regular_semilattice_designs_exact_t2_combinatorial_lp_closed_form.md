# Sweep #309 — Regular Semilattice Designs & Combinatorial LP Bound: Unified q-Analog Exact Closed-Form Non-Trivial t=2 Solution Beating Rao (H(2j,2)) & Fisher (J(2m,m)) (`arXiv:2612.00648`)

- **Date (UTC):** 2026-12-02T11:51:00Z
- **Original author(s):** Michael Kiermaier & Lukas Klawuhn ([arXiv:2612.00648](https://arxiv.org/abs/2612.00648))
- **Contribution:** `contributions/2026-12-02_regular-semilattice-designs-exact-t2-combinatorial-lp-closed-form-and-delsarte-audits` (#289)
- **Verification:** Python `0/0/0` (`5820b5a21234b60f`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Complete Pure-$\mathbb{Q}$ Audit (`6/6` examples):** independently verified primal $\mathbf{a}$, $\nu$-distribution $\mathbf{w}$, LP constraints, and exact Eberlein/Krawtchouk dual distributions $\hat{\mathbf{a}}$ for `4-(24,12)`, `OA(N,7,2,4)` (comb+Delsarte), `6-(19,9)` (comb+Delsarte), and `OA(N,5,2,2)`.
  - **Unified $q$-Analog Adjacent-Pair Theorem (Extending Corollary 5 to the Non-Trivial $t=2$ Regime):** proves $f_k^{(q)}(s) = ([s]_q - [k]_q)([s]_q - [k+1]_q) \ge 0$ solves the $t=2$ combinatorial LP in exact closed form across all 20 benchmark Johnson, $q$-Johnson, and Hamming schemes with exact 2-point primal optimality on $\{k, k+1, m\}$.
  - **Infinite Families Beating Rao & Fisher:** proves for every even binary Hamming scheme $H(2j,2)$ ($j \ge 2$) that $k=j-1$ yields exact optimum $B^*=2j+2=m+2 > m+1$ (Rao) with primal $(j, j+1, 1)$ (certified for all $j$ in Lean 4!), ternary Hamming beats Rao (`27/2>11, 15>13, 135/7>17`), and $J(2m,m)$ beats Fisher $2m$ for $m \ge 4$.
