# arXiv:2612.07207 (`math.CO`) — Hamiltonian Cycles Through Two Independent Edges in 2-Connected Regular Graphs

- **Title:** Hamiltonian cycles through two independent edges in 2-connected regular graphs
- **Authors:** Xia Li (Taiyuan Normal University), Weihua Yang (Taiyuan University of Technology)
- **arXiv ID:** `2612.07207`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Tight $2K_2$ Hamiltonicity Bound (`thm3`):** Every $2$-connected, $k$-regular graph $G$ on at most $2k - 2$ vertices contains a Hamiltonian cycle passing through any two prescribed independent edges $e_1 = uv$ and $e_2 = wz$, refining Hao Li's $3k-1$ single-edge theorem (`thm1`) and Li–Yang's $2k$ $P_3$-theorem (`thm2`).
2. **Exact Extremal Family at $n = 2k - 1$ (`sec1`):** For every even $k \ge 4$, the graph $G = \frac{k}{2} K_2 \vee (k-1) K_1$ on $k + (k-1) = 2k - 1$ vertices is $2$-connected and $k$-regular, yet contracting any two edges $e_1, e_2 \in \frac{k}{2}K_2$ leaves an unbalanced bipartite skeleton ($k-2$ vs $k-1$) with extra edges only in the smaller side, forbidding any Hamiltonian cycle containing both $e_1$ and $e_2$.
3. **End-Vertex Degree Criterion (`thm9`):** The structural proof combines degree-sum Hamilton-connectivity ($d(u) + d(v) \ge |P| + 1$ for longest path endpoints) with cut-pair elimination on $2k - 2$ vertices.

## Verification Artifacts
- Exact Python verifier: `verify_hamiltonian_cycles_two_independent_edges.py` (pure stdlib graph verifier building $\frac{k}{2}K_2 \vee (k-1)K_1$ for $k=4,6,8$, proving $k$-regularity, $2$-connectivity, Hamiltonian existence, yet exact non-existence of any Hamiltonian cycle using two edges of $\frac{k}{2}K_2$ at $k=4$ by exhaustive permutation check; plus exhaustive check on octahedron $K_{2,2,2}$ at $k=4, n=6=2k-2$).
- Formal Lean 4.36.0 module: `lean/HamCyclesTwoIndepEdges.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
