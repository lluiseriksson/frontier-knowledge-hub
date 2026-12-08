# arXiv:2612.09149 — Subpolynomial Coloring of Rectangle Delaunay Graphs

- **Author:** Chaya Keller
- **arXiv:** `2612.09149`
- **Contribution ID:** `2026-12-08_rectangle_delaunay_subpoly_coloring`

## Formalized Results
Exact zero-float combinatorial/rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact planar rectangle Delaunay graph $\D(P)$ on rank grids (`sec:model`): explicit verification of rectangle-blocker adjacency and rank-preservation across diverse 2D point configurations.
2. Exact coarse-grid frontier separation (`sec:overview`, `sec:geometry`): verifying explicitly across $r\times r$ coarse cells that two non-frontier points in distinct coarse rows and distinct coarse columns NEVER form an edge in $\D(P)$.
3. Exact proof of Lemma `lem:chains` and rule `eq:star`: coloring any weakly monotone chain by longest strictly increasing subchain length $\ell(p) \bmod 3$ yields a valid 3-coloring in $G(P)$, and splitting by first-in-row vs first-in-column decomposes the $8$ child frontier chains into $48$ type-1 / type-2 families ($24$ each) with $\le 1$ point per thin row/column.
4. Subpolynomial probabilistic survival bound (`sec:overview`): $N / (2 \max\{M, A\})$ and greedy independent-set to chromatic-number amplification $\chi(\D(P)) \le \exp(O(\log n / \log\log n))$, resolving the Chen–Pach–Szegedy–Tardos conjecture $\alpha(n) = \Omega(n^{1-o(1)})$.
