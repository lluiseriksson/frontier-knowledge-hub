# Radar Sweep #111 — `arXiv:2611.38026` (Yu, Romaniello, Liu, & Hao, The Heawood Graph and the Indicated Domination Game)

- **Date:** `2026-12-01`
- **Source:** Xiaoxiang Yu, Federico Romaniello, Jianbing Liu, & Rong-Xia Hao, *"The Heawood graph and the indicated domination game"* (`arXiv:2611.38026`, `math.CO`)
- **Contribution:** **Contribution #124** — [`contributions/2026-12-01_heawood-indicated-domination-pg23-resolution-k-turn-opening-and-d-regular-bounds/NOTE.md`](../contributions/2026-12-01_heawood-indicated-domination-pg23-resolution-k-turn-opening-and-d-regular-bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-01-133`
- **Status:** `completed_verified` (`OVERALL: ALL PASS` exact-$\mathbb{Z}/\mathbb{Q}$ SHA-256 `19abee9a59cacec9` + Lean 4.36.0 `7/7` theorems, `1/7` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

## Key Sharpenings & Verified Results

1. **Affirmative Resolution of Open Question 5.3 for $q = 3$ ($\mathrm{PG}(2, 3)$):** Proves unconditionally that $\gi(H_{\mathrm{PG}(2, 3)}) = 13 = 3^2 + 3 + 1 < 14 = \ggr(H_{\mathrm{PG}(2, 3)})$ via the explicit deterministic Dominator policy `rule_sum_only`, exhaustively certified over all `14,048` reachable dominated bitmask states (alongside exact minimax $\gi(H_2) = 8$ on Heawood). Also generalizes `Theorem 2.3` to arbitrary $k$-turn 1-gain openings ($n \le (2d + 1)k$), forcing $k \ge q$ on every projective plane of order $q \ge 2$.
2. **Exact Cubic-Bipartite Survey (`Question 5.2`):** Certifies exact $\gi(G) = \alpha(G) = n/2$ on Möbius–Kantor $GP(8, 3)$ ($n = 16, \gi = 8$), Pappus ($n = 18, \gi = 9$), and Desargues $GP(10, 3)$ ($n = 20, \gi = 10$).
3. **$d$-Regular Generalization of `Theorem 3.1` & Exact Crossover at $n = 22$:** Strictly beats the $2/3$ bound for every $d \ge 2$ via $M_3(d) = d^3 - d^2 + d + 1$, giving $\gi(G) \le (\frac{2}{3} - \frac{d - 1}{3 M_3(d)})n$, and formalizes the cubic bounds $20/33$ vs $(109n + 2)/180$ with exact crossover $n = 22$ ($40/3$).
4. **0-Axiom Lean 4 Kernel Proof of `Lemma 2.1` Across All $\binom{14}{4} = 1,001$ 4-Subsets of Heawood:** Exhaustively certifies every 4-subset dominates $\ge 10$ vertices (`364` tight 4-subsets, **0 axioms**), plus formalizes $\gi(\TT(B)) - \alpha(\TT(B)) = \tau(B)$ and audits $A^T A = q I_v + J_v$ (`1,179` entries for $q \in \{2, 3, 5\}$).
