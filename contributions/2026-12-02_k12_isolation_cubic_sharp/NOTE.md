# $K_{1,2}$-Isolation in Triangle-Free Cubic Graphs: Complete Classification Through Order 16, Brand-New Nonbipartite Equality Graph $K_{12}$, Unified 2-Switch Structure, and Maximum-Cut Rigidity (`arXiv:2611.39474`)

- **Target paper:** Yasemin Büyükçolak and Fatih Yetgin, *"$K_{1,2}$-Isolation in Triangle-Free Cubic Graphs"*, [`arXiv:2611.39474`](https://arxiv.org/abs/2611.39474) (2026).
- **Open problems addressed:**
  - **Problem 1 (`prob:nonbipartite-equality`):** Characterize all connected nonbipartite triangle-free cubic graphs satisfying $\iota_1(G) = |V(G)|/4$ (the paper exhibited only a single example: $J$ of order $16$ and girth $5$).
  - **Problem 2 (`prob:equality-criticality`):** Determine whether every connected triangle-free cubic graph satisfying $\iota_1(G) = |V(G)|/4$ is vertex-critical ($\iota_1(G - v) = \iota_1(G) - 1$ for all $v \in V(G)$).

---

## Summary of Main Results

### 1. Complete Exhaustive Classification Through Order 16 (OEIS A014371: `816/816` Graphs)
By complete triangle-free 2-switch BFS verified by exact graph isomorphism and exact hitting-set computation of $\iota_1(G)$, we classify **every** connected triangle-free cubic graph of order $n \in \{8, 12, 16\}$ attaining $\iota_1(G) = n/4$ (`2 + 22 + 792 = 816` graphs, matching OEIS A014371 exactly):

| Order $n$ | Connected TF Cubic Graphs (A014371) | All Bipartite Equality Graphs | All Nonbipartite Equality Graphs | Unified $H_k$ 2-Switch Realization | Girth & $(c_4, c_5, c_6)$ | Vertex-Critical? |
|---:|---:|---|---|---|---|---|
| **8** | **2 / 2** | $H_2 = Q_3$ | **$M_8$** *(overlooked in Sec. 4)* | $M_8 \cong H_2(\mathrm{ab}(0,1))$ | $4,\ (4, 8, 4)$ | **Yes** ($\iota_1(M_8 - v) = 1$) |
| **12** | **22 / 22** | $H_3$ | **$K_{12}$** *(NEW unique!)* | $K_{12} = H_3(\mathrm{ab}(0,1))$ | $4,\ (1, 6, 12)$ | **Yes** ($\iota_1(K_{12} - v) = 2$) |
| **16** | **792 / 792** | $H_4,\ M = \mathrm{GP}(8,3)$ | **$J$** *(proved unique!)* | $J \cong H_4(\mathrm{ab}(0,1), \mathrm{ab}(2,3))$ | $5,\ (0, 8, 8)$ | **Yes** ($\iota_1(J - v) = 3$) |

Two notable findings emerge directly from this classification:
1. **$M_8$ was overlooked in Section 4:** Although the authors proved $\iota_1(M_n) = \lceil n/6 \rceil$ in Proposition `prop:mobius-isolation`, they omitted that at $n = 8$ the Möbius ladder $M_8$ is a connected nonbipartite triangle-free cubic graph with $\iota_1(M_8) = \lceil 8/6 \rceil = 2 = 8/4$.
2. **Brand-new unique order-12 nonbipartite equality graph $K_{12} = H_3(\mathrm{ab}(0,1))$:** Replacing the two intra-block edges $\{a_0 b_0, a_1 b_1\}$ of $H_3$ with $\{a_0 a_1, b_0 b_1\}$ yields the unique connected nonbipartite triangle-free cubic graph of order $12$ with $\iota_1(G) = 3 = 12/4$. It has girth $4$ (`1` $C_4$, `6` $C_5$, `12` $C_6$), exact maximum cut $16$ (`|E(R)| = 2`), and is vertex-critical.
3. **Uniqueness of $J$ at order 16:** Across all `792` connected triangle-free cubic graphs of order $16$, $J$ is the **unique** nonbipartite equality graph (and $H_4, M, J$ are the only three equality graphs overall).

### 2. Unified Bipartite-Class `ab`-2-Switch Theorem & Order-20 Cutoff
All three nonbipartite equality graphs for $n \le 16$ arise from the bipartite family $H_k$ via the **exact same** bipartite-class 2-switch $\{a_i b_i, a_j b_j\} \mapsto \{a_i a_j, b_i b_j\}$:
- $M_8 \cong H_2(\mathrm{ab}(0,1))$ via the explicit bijection $[0, 3, 2, 1, 5, 6, 7, 4]$,
- $K_{12} = H_3(\mathrm{ab}(0,1))$,
- $J \cong H_4(\mathrm{ab}(0,1), \mathrm{ab}(2,3))$ via the explicit bijection $[0, 3, 2, 1, 5, 6, 7, 4, 13, 14, 15, 12, 8, 11, 10, 9]$ (and also $\cong H_4(\mathrm{ab}(0,1), \mathrm{cd}(2,3)) \cong H_4(\mathrm{ab}(0,2), \mathrm{cd}(1,3))$).

Three exhaustive obstruction sweeps delineate the boundary of this construction:
- **Order-20 $H_5$ cutoff:** Testing all $26^2 = 676$ `(ab, cd)` matching-switch pairs on $H_5$ ($n = 20$) produces **0** nonbipartite equality graphs ($\iota_1 \le 4 < 5$).
- **Möbius–Kantor rigidity:** Testing all triangle-free single 2-switches of $M = \mathrm{GP}(8,3)$ produces **0** nonbipartite equality graphs.
- **2-edge-cut obstruction:** Testing 2-sums $G_1 \oplus_2 G_2$ over $\{K_{3,3}, P_{10}, M_{10}\}$ produces **0** equality graphs.

### 3. General Maximum-Cut Rigidity Theorem (Necessary Condition for Problem 1)
Let $G$ be any connected triangle-free cubic graph of order $n = 4k$ with $\iota_1(G) = k$, and let $V(G) = A \sqcup B$ be **any** maximum cut with cut subgraph $F$ and non-cut matching $R$. Then necessarily:
1. $\gamma_t(F) = n/2 = 2k$;
2. every minimum total dominating set $D$ of $F$ is **perfectly balanced**: $|D \cap A| = |D \cap B| = k$;
3. **both** $D \cap A$ and $D \cap B$ are minimum $K_{1,2}$-isolating sets of $G$.

Exhaustive verification confirms this across all `19/19` maximum cuts of $M_8$ (`4` cuts, `max_cut = 10`), $K_{12}$ (`2` cuts, `max_cut = 16`), and $J$ (`13` cuts, `max_cut = 20`).

### 4. Problem 2 Confirmation Through Order 16 & Arbitrary-Max-Cut Obstruction
- **Affirmative resolution through $n \le 16$:** Every connected triangle-free cubic equality graph of order $n \le 16$ (`7/7` graphs, `88/88` vertex deletions) is vertex-critical: $\iota_1(G - v) = n/4 - 1$.
- **Exact obstruction to naive max-cut extension:** On $K_{12} - v$ for every vertex $v \in \{8, 9, 10, 11\}$ (the unswitched $Q_2$ block), there exists a maximum cut of size $13$ (explicitly $A_0 = \{3, 4, 5, 7, 9, 11\}$, $B_0 = \{0, 1, 2, 6, 10\}$ on $K_{12} - 8$) whose cut subgraph $F_v$ has $\gamma_t(F_v) = 6 > 5 = \lfloor 11/2 \rfloor$ and $\min(d_A, d_B) = 3 > 2 = \iota_1(K_{12} - v)$. Thus the Section 2 arbitrary-max-cut argument cannot be ported verbatim to $G - v$ without cut selection.
- **Existence of favorable max-cuts:** For all `36/36` vertex deletions of $M_8, K_{12}, J$, there **does** exist a maximum cut of $G - v$ with $\min(d_A, d_B) = n/4 - 1$, directly certifying vertex-criticality via Theorem 7 (`vertex_criticality_from_fv_cut`).

### 5. General $r$-Regular Lower Bound & Exact Cubic $n/7$ Rigidity
For any $r$-regular graph ($r \ge 2$) and partition $V = S \sqcup T \sqcup U$ with $|T| \le r|S|$ and $(r-1)|U| \le e(T, U) \le (r-1)|T|$, we prove $n \le (2r + 1)|S|$, recovering $\iota_1(G) \ge \lceil n/7 \rceil$ at $r = 3$, and show that cubic equality $n = 7|S|$ forces $|T| = |U| = 3|S|$, $e(T, U) = 6|S|$, and (via $2 \mid |U|$ from the residual matching $G[U]$) $2 \mid |S|$ and $14 \mid n$.

---

## Verification Artifacts

- **Exact Zero-Float Verifier:** [`src/verify_k12_isolation_cubic_sharp.py`](src/verify_k12_isolation_cubic_sharp.py) — pure Python stdlib, passes `python -W error`, emits SHA-256 certificate [`certificates/k12_isolation_cubic_sharp_cert.json`](certificates/k12_isolation_cubic_sharp_cert.json) (`f2fa78d962f5a4aa6c1bef46fc8d9f20e18c197e462be00b13b306c5c9b7ecca`).
- **Lean 4.36.0 Formalization:** [`lean/K12IsolationCubicSharp.lean`](lean/K12IsolationCubicSharp.lean) — **18/18** zero-dependency theorems compiled with `lean -DwarningAsError=true` (`LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, with **10/18** pure `[propext]`-only in-kernel `decide` verifications of $M_8$, $K_{12}$, $J$, unified 2-switch bijections, vertex-criticality witnesses, and the $K_{12} - 8$ arbitrary-max-cut obstruction).
