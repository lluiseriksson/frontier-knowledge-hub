# Cycle 1428 — Generalized $k$-Independence Number in Bounded-Degree Trees

- **arXiv ID**: `2612.06361` (`math.CO`, `cs.DM`)
- **Authors**: Meiqin Wang, Min Xu, Ning Zhang
- **Title**: *On the generalized $k$-independence number in trees with maximum degree at most $\Delta$*

## Key Mathematical Structure
1. **Generalized `k`-Independence vs `k`-Vertex Cover Duality (`thm:mis`)**: For any graph `G`, `\alpha_k(G) + \tau_k(G) = |V(G)|`, computed constructively on trees via deepest-subtree greedy `k`-proper vertex selection.
2. **Decomposition into Bounded Building Blocks (`thm:sequence`, `\mathcal{T}_{\Delta, k}`)**: Every component `T_i \in \mathcal{T}_{\Delta, k}` satisfies `k \le |V(T_i)| \le (\Delta - 1)(k - 1) + 1`, splitting any tree `T` with `\Delta(T) \le \Delta` into a chain `H \oplus T_s \oplus \dots \oplus T_1` (`|V(H)| \le k - 1`).
3. **Sharp Upper Bound Piecewise Formula (`thm:upper!`)**: Writing `n = p M + q` with `M = (\Delta - 1)(k - 1) + 1` and `0 \le q < M`, every tree of order `n \ge k` and maximum degree `\le \Delta` satisfies `\alpha_k(T) \le f(\Delta, k)` equal to `n - p` for `q \le k - 1` and `n - p - 1` for `q \ge k`, matching `ceil/floor((M - 1)n / M)`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (exact greedy tree `alpha_k` + extremal block verification vs `f(Delta, k)`, zero float): [verify_tree_k_independence_degree.py](verify_tree_k_independence_degree.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [TreeKIndependenceDegree.lean](lean/TreeKIndependenceDegree.lean)
