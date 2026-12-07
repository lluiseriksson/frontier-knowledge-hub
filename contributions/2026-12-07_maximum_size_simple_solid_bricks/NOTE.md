# arXiv:2612.07227 (`math.CO`) — The Maximum Size of Simple Solid Bricks

- **Title:** The Maximum Size of Simple Solid Bricks
- **Authors:** Tong Zhang, Wei Li (Northwestern Polytechnical University)
- **arXiv ID:** `2612.07227`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Resolution of Murty's Conjecture (`thm:main`):** Every simple solid brick $G$ on $n$ vertices satisfies $|E(G)| \le 2n - 2$ (tightening the prior $n^2/4$ bound to exact linear optimal). Equality is attained for every even $k \ge 4$ by three families: odd wheels $W_k$, $K_4$-capped cylinders $B_k$, and chorded Möbius ladders $D_k$.
2. **Resolution of Lucchesi–Murty's 4-Connectivity Problem (`cor:no4conn`):** Since $2|E(G)| \le 4n - 4 < 4n$, the average degree is strictly below $4$, proving no $4$-connected solid brick exists.
3. **Sharp Four-Cubic-Vertex Bound (`cor:cubic`):** Every simple solid brick has at least $4$ cubic (degree-$3$) vertices (since bricks have $\delta \ge 3$ and $3n_3 + 4(n-n_3) \le 4n-4 \implies n_3 \ge 4$), attaining equality $n_3 = 4$ if and only if $|E(G)| = 2n - 2$ and $\Delta(G) \le 4$ (realized by $B_k$).

## Verification Artifacts
- Exact Python verifier: `verify_maximum_size_simple_solid_bricks.py` (pure stdlib graph builder constructing $W_k, B_k, D_k$ for $k=4,6,8$, verifying simple nonbipartite 3-connectivity, $|E| = 2|V|-2$ tightness, handshake cubic lower bound $n_3 \ge 4$, and verifying $B_k$ achieves exact `cor:cubic` equality $n_3 = 4$ and $\Delta = 4$).
- Formal Lean 4.36.0 module: `lean/MaxSizeSimpleSolidBricks.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
