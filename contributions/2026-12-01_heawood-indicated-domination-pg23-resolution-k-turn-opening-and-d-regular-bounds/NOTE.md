# Affirmative Resolution of Question 5.3 for $\mathrm{PG}(2, 3)$, Exact $k$-Turn Opening Thresholds, $d$-Regular Linear Bounds, and a 0-Axiom Heawood Kernel Audit

- **Target paper:** Xiaoxiang Yu, Federico Romaniello, Jianbing Liu, & Rong-Xia Hao, *"The Heawood graph and the indicated domination game"* (`arXiv:2611.38026`).
- **Date:** `2026-12-01`
- **Verification stack:**
  - Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ Python verifier: `src/verify_heawood_indicated_domination_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `19abee9a59cacec947aa953bea96c60c3c08813c308b1e537a9d152ac5d61c64`).
  - Zero-dependency Lean 4.36.0 formalization: `lean/HeawoodIndicatedDominationSharp.lean` (`7/7` theorems compiled with `-DwarningAsError=true`, `EXIT 0`, `6.85s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all `7/7` theorems, including a **0-axiom** kernel proof of `Lemma 2.1` over all $\binom{14}{4} = 1,001$ 4-subsets of the Heawood graph).

---

## Executive Summary

Yu, Romaniello, Liu, and Hao (`arXiv:2611.38026`) refute Brešar et al.'s bipartite indicated-domination conjecture via the Heawood graph $H = H_{\mathrm{PG}(2, 2)}$ ($\gi(H) = \ggr(H) = 8 > \alpha(H) = 7$), characterize $H$ by a 2-turn gain-1 opening property (`Theorem 2.3`), construct connected cubic bipartite graphs with unbounded $\gi - \alpha$, prove $\gi(G) \le \frac{20}{33} n$ and $\gi(G) \le \frac{109n + 2}{180}$ for cubic graphs (`Theorem 3.1`), and prove $q^2 + q + 1 \le \gi(H_\Pi) \le \ggr(H_\Pi) = q^2 + q + 2$ for every projective plane $\Pi$ of order $q \ge 2$ (`Proposition 4.1`), leaving **Open Question 5.3** asking whether $\gi(H_q) = q^2 + q + 1$ holds for every prime power $q \ge 3$.

In this note we prove and formally verify **four unconditional results**:

1. **Theorem 1 (Affirmative Resolution of Open Question 5.3 for $q = 3$ & Exact $k$-Turn Opening Threshold $k \ge q$):**
   - For the incidence graph $H_3$ of $\mathrm{PG}(2, 3)$ ($26$ vertices, $4$-regular bipartite, $\alpha(H_3) = 13$, $\ggr(H_3) = 14$), we prove unconditionally that
     $$\gi(H_3) \;=\; 13 \;=\; 3^2 + 3 + 1 \;<\; 14 \;=\; \ggr(H_3),$$
     via the explicit deterministic Dominator policy `rule_sum_only` ($\arg\max_{x \notin D} \sum_{u \in N[x]} |N[u] \setminus D|$), exhaustively certified across all `14,048` reachable dominated bitmask states against every legal Staller reply (alongside exact minimax certification of $\gi(H_2) = 8$ on the Heawood graph).
   - Generalizing `Theorem 2.3` ($n \le 4d + 2$ at $k = 2$) to arbitrary $k$-turn openings (`k_turn_one_gain_opening_bound`): if Staller forces a position where every undominated vertex has a gain-1 reply after $k$ turns on a $d$-regular graph of order $n$, then $n \le (2d + 1)k$. On the incidence graph $H_\Pi$ of **any** projective plane of order $q \ge 2$ ($n = 2(q^2 + q + 1)$, $d = q + 1$), this forces (`projective_plane_min_one_gain_turns`):
     $$k \;\ge\; \left\lceil \frac{2(q^2 + q + 1)}{2q + 3} \right\rceil \;=\; q \qquad (\text{for all } q \ge 2),$$
     explaining structurally why the Heawood 2-turn trap ($k = 2$) breaks immediately for every $q \ge 3$.

2. **Theorem 2 (Exact Survey of Celebrated Cyclically $\ge 4$-Edge-Connected Cubic Bipartite Graphs, `Question 5.2`):**
   - Exhaustively certifies exact equality $\gi(G) = \alpha(G) = n(G)/2$ on three classic symmetric girth-6 cubic bipartite graphs above order 14:
     - **Möbius–Kantor $GP(8, 3)$** ($n = 16$, cyclically 4-edge-connected): exact minimax $\gi = 8 = \alpha$ (`1,175` states),
     - **Pappus graph** ($n = 18$, cyclically 6-edge-connected): exact $\gi = 9 = \alpha$ (`607` certified states),
     - **Desargues graph $GP(10, 3)$** ($n = 20$, cyclically 6-edge-connected): exact $\gi = 10 = \alpha$ (`1,200` certified states).

3. **Theorem 3 (Exact $d$-Regular Generalization of `Theorem 3.1` Strictly Beating $2/3$ & Exact Crossover at $n = 22$):**
   - Using the exact radius-3 Moore ball identity $M_3(d) = 1 + d + d(d - 1) + d(d - 1)^2 = d^3 - d^2 + d + 1$ (`moore_ball_radius3_identity`) together with Stage 1 (gain $d + 1$) and `Lemma 2.2` (`d_regular_linear_bound_step`), every $d$-regular graph ($d \ge 2$) satisfies
     $$\gi(G) \;\le\; \left(\frac{2}{3} - \frac{d - 1}{3(d^3 - d^2 + d + 1)}\right) n \;<\; \frac{2}{3} n$$
     (and strictly smaller connected slope with $M_3(d) - 2$ for $d \ge 3$), strictly improving the authors' $2n/3$ remark (Section 3) for every $d \ge 2$.
   - Formalizes both cubic bounds $33\,\gi(G) \le 20 n$ and $180\,\gi(G) \le 109 n + 2$ and their exact crossover identity $180(20n) - 33(109n + 2) = 3(n - 22)$ at $n = 22$ (value $40/3$, `cubic_linear_bounds_and_crossover`).

4. **Theorem 4 (0-Axiom Lean 4 Kernel Proof of `Lemma 2.1` Across All $\binom{14}{4} = 1,001$ 4-Subsets of Heawood & Exact Assembly/Rank Audit):**
   - Exhaustively certifies `Lemma 2.1` inside the Lean 4 kernel with **literally 0 axioms** (`heawood_lemma21_all_1001_subsets_kernel_cert`): every one of the $\binom{14}{4} = 1,001$ 4-subsets of $H$ dominates at least $10$ vertices, with exact equality $= 10$ attained on `364` tight 4-subsets (including $\{0, 1, 7, 8\}$).
   - Formalizes `Proposition 2.7`'s assembly gap $\gi(\TT(B)) - \alpha(\TT(B)) = \tau(B)$ (`heawood_assembly_gap_equals_tau`) and verifies $A^T A = q I_v + J_v$ (`Proposition 4.1`) across `1,179` matrix entries for $q \in \{2, 3, 5\}$.

---

## Reproduction

```bash
python contributions/2026-12-01_heawood-indicated-domination-pg23-resolution-k-turn-opening-and-d-regular-bounds/src/verify_heawood_indicated_domination_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_heawood-indicated-domination-pg23-resolution-k-turn-opening-and-d-regular-bounds/lean/HeawoodIndicatedDominationSharp.lean
```
