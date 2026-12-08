# Notes on arXiv:2612.08585 — Structural Characterization and $O(n^2 + m)$ Recognition of Metrizable Graphs

- **arXiv ID:** `2612.08585`
- **Title:** *Structural Characterization and Recognition of Metrizable Graphs*
- **Authors:** Zhiyuan Liu, Wenwei Zhang, Xianyue Li
- **Domain:** Metric Graph Theory / Structural Combinatorics / Algorithms (`math.CO`, `cs.DM`)

## Core Mathematical Structure Verified

1. **Length Characterizations for Theta, $K_4$, $W_4$, and $K_5 - e$ Subdivisions (`thm:theta`–`thm:k5e-length`):**
   A graph is metrizable iff every consistent path system can be realized as shortest paths under positive edge weights. On terminal subdivisions:
   - **Theta ($K_{2,3}$):** arms $(a, b, c) \ge 2$ are metrizable iff $\min(a,b,c) = 2$ or $a=b=c=3$.
   - **$K_4$:** long edge set $L$ is metrizable iff $|L|\le 2$, OR $|L|=3$ is a path with middle length $2$ or $(2,3,2)$, OR $|L|=3$ is a triangle/star of all lengths $2$.
   - **$W_4$:** degree-incidence double counting on $j$ long edges including $s$ spokes forces $\sum_{i=1}^4 k_i = 2j - s$ and $j + 1 - k_i \le 3$ (deleting spoke $i$ preserves metrizability into $K_4$), immediately ruling out $j \ge 4$ (where $k_i \ge 2 \implies 2j - s \ge 8 \implies j=4, s=0 \implies$ forbidden $(4,2,2)$ triangle) and classifying exact $(7, 8)$-vertex configurations $U_7^1, U_7^2, U_7^3, U_8^1$.
   - **$K_5 - e$:** either a matching of $\le 2$ high--low edges, two incident length-$2$ high--low edges ($A_7^1, A_7^2$), or a length-$2$ high--high edge with at most one disjoint length-$2$ high--low edge ($A_7^3$).

2. **Exact Realizability Distance Profiles (`eq:profile-vector`, `thm:crsh`):**
   Every parameter family $C_0(S, f, u)$, $C(S, f, u; e)$, and $K(f, u)$ satisfies all triangle inequalities across the $5$-vertex core $K_5$ ($\binom{5}{3}\cdot 3 = 30$ triangle inequalities) together with exact prescribed shortest-path equality on the core routes $Q_{14}, Q_{23}, Q_{34}, Q_{01}, Q_{02}$ and non-empty common merging intervals $(-30, 30), (-10, 20), (-20, 40)$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_metrizable_graphs_recognition.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/MetrizableGraphsRecognition.lean` (`20` constructive `Init`-only theorems in `namespace MetrizableGraphsRecognition`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
