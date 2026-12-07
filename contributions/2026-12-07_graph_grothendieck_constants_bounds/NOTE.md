# arXiv:2612.07169 (`math.CO`, `math.FA`) — Quantitative Bounds for Graph Grothendieck Constants

- **Title:** Quantitative bounds for graph Grothendieck constants
- **Authors:** Jinsong Wu, Fulin Yang
- **arXiv ID:** `2612.07169`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Refutation of the $\kappa(G) = \Omega(\log \vartheta(\overline{G}))$ Scaling (`thm:counterexample-ammn`):** Constructing triangle-free $7$-bit Hamming-distance graphs $G_m$ ($m \ge 3$) with $d_H(x_h, y_h) \in \{5,6,7\}$ across distinct color classes yields $\vartheta(\overline{G_m}) = \chi(G_m) = m$ while the graph Grothendieck constant satisfies $\kappa(G_m) \le 8(12\log(8m))^{\alpha}$ with $\alpha = \frac{\log(621/211)}{\log 3} < 1$, forcing $\kappa(G_m)/\log \vartheta(\overline{G_m}) \to 0$.
2. **Pigeonhole Odd-Girth & Triangle-Freeness Obstruction (`sec2`):** Three $7$-bit binary words must realize at least $7$ pairwise bitwise agreements across their three vertex pairs, contradicting edge-wise agreement cap $\le 2$ ($3\cdot 2 = 6 < 7$). On an odd cycle of length $\ell$ with coordinate count $D$ and $\le k$ agreements per edge, $\ell k \ge D$ forces odd girth to infinity.
3. **Ternary Rank-$3$ Sign Correlation Identity (`lem:ternary-rank-three`):** Using three planar unit vectors $q_1, q_2, q_3$ at pairwise inner product $-1/2$ satisfying $\sum q_r = 0$, $\sum q_r q_r^T = \frac{3}{2}I_2$, and $\sum |\langle q_r, y\rangle| \le 2\|y\|_2$ yields exact expectation identity $\mathbb{E}(\sigma_v \sigma_w) = \frac{8+3a}{27} \langle u_v, u_w\rangle$ on $3$-dimensional unit embeddings.

## Verification Artifacts
- Exact Python verifier: `verify_graph_grothendieck_constants_bounds.py` (pure stdlib zero-float verification of the 7-bit triangle-free agreement bound $6 < 7$ by exhaustive $2^3$ coordinate audit, odd-cycle $\ell k \ge D$ girth constraint, exact $\mathbb{Q}(\sqrt{3})$ verification of the 3-frame identities $\sum q_r = 0$, $\sum q_r q_r^T = \frac{3}{2}I_2$, and $(8+3a)/27$ correlation check, plus $621/211 < 3 \implies \alpha < 1$).
- Formal Lean 4.36.0 module: `lean/GraphGrothendieckBounds.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
