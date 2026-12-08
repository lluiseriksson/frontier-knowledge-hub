# arXiv:2612.09165 — On the Ratio Limit Theorem for Lattice Clusters

- **Authors:** Neal Madras, Johann Peters
- **arXiv:** `2612.09165`
- **Contribution ID:** `2026-12-08_lattice_cluster_ratio_limit`

## Formalized Results
Exact zero-float combinatorial/rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact hypercubic lattice $\mathbb Z^2$ self-avoiding walk (`w_N`) and translation-normalized site animal / polyomino (`|C_N^*|`) counts (`1, 2, 6, 19, 63`) and graph incidence bounds $|S(G)| - 1 \le |B(G)| \le \frac{D}{2}|S(G)|$.
2. Exact algebraic verification of Madras & Peters' $\Upsilon$-Trick (`sec:trick`, `lem-trick`, `thm-strong_RLT`): showing that Cluster Axioms `(CA1')`, `(CA3)`, and `(CA5')` automatically imply `(CA6)` ($\mathcal G_{N+1} \ge \Upsilon \mathcal G_N$) with $\Upsilon = \frac{\theta}{2}(1 + \Delta_2/\varepsilon)^{-1}$, eliminating the extra hypothesis of Madras (1999).
3. Exact hypercubic lattice doubling `Db(G)` & parity-avoidance embedding (`lem-all_homeotopies_are_embeddable`): proving every site in `Db(G)` has at most $1$ odd coordinate while paths in $\mathbb Z^d$ ($d \ge 3$) avoid `Db(G)` cleanly using $\ge 2$ odd coordinates (`max_deg <= 2*d`), plus bond/site bijection $B_N[H] = A_{N-r}[H]$.
4. Eulerian cycle bipartite parity theorem (`thm-homeo_RLT`): $A_k[H] = \emptyset$ for odd $k$ whenever all vertices of $H$ have even degree, with gap-2 ratio limit $\mu^2$.
