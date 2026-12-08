# Cycle #2012 — Batched Grover Phase-Oracle & Geometric Maxima Complexity (`arXiv:2612.11694`)

- **Paper:** Khaled Elbassioni, Saurabh Ray, *Batched Grover Search for Problems in Computational Geometry*, [`arXiv:2612.11694`](https://arxiv.org/abs/2612.11694) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational/quantum verifier: [`verify_batched_grover_geometry.py`](./verify_batched_grover_geometry.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/BatchedGroverGeometry.lean`](./lean/BatchedGroverGeometry.lean)

## Verified Core Results
1. **Multi-Oracle Phase-Kickback Transformation & Query Amortization (`eq:phase`, `thm:batched-grover`):** Joint superposition phase oracle $\bigotimes_{t=1}^k |i_t\rangle |0\rangle_{\mathrm{work}} \mapsto (-1)^{\sum_{t=1}^k u_t F(i_t)} \bigotimes_{t=1}^k |i_t\rangle |0\rangle_{\mathrm{work}}$ composes additively over $\mathbb{F}_2$ ($\bigoplus_{t=1}^k u_t F(i_t)$), while $k$-batched threshold amplification yields exact query-product saving $m \cdot k \le (m + k)^2/4$ over independent search runs.
2. **Planar Pareto-Maxima & Convex Hull Dominance Order (`thm:main`, `thm:hull`):** Dominance partial order $(x_1, y_1) \prec (x_2, y_2) \iff x_1 \le x_2 \wedge y_1 \le y_2$ satisfies irreflexive-antisymmetric maximal filtering and exact hull vertex upper bounds $h \le n$.
