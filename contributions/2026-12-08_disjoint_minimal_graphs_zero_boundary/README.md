# Disjoint Minimal Graphs with Zero Boundary Values (`arXiv:2612.11276`)

- **Cycle:** `#1872` | **Contrib:** `#18383` | **Domain:** `math.DG` (Minimal Surfaces & Elliptic PDEs)
- **Paper:** *Disjoint minimal graphs with zero boundary values*, `arXiv:2612.11276`
- **Python Verifier:** [`verify_disjoint_minimal_graphs_zero_boundary.py`](./verify_disjoint_minimal_graphs_zero_boundary.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/DisjointMinimalGraphsZeroBoundary.lean`](./lean/DisjointMinimalGraphsZeroBoundary.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Optimal Component Cardinality Bounds (`Thm. main`, `Cor. connected-graph`):** Any family $\{D_i\}_{i \in \mathcal{I}}$ of nonempty disjoint connected open subsets of $\mathbb{R}^2$ supporting positive minimal graphs $u_i > 0$ ($u_i|_{\partial D_i} = 0$) satisfies $|\mathcal{I}| \le 2$; if growth is sublinear ($\frac{1}{r}\sup_{D \cap B_r}|u| \to 0$), at most $1$ component supports $u \not\equiv 0$.
2. **Height--Curvature Pointwise Bound (`Lem. sharp-curvature`):** Along minimal graph $M = \{(x, u(x))\}$ with downward/upward normal $\nu = (1 + |Du|^2)^{-1/2}$ and curvature magnitude $\kappa = \sqrt{-K_g}$,
   $$u(p)\kappa(p) \le \nu(p) \iff u(p)^2 (-K_g(p)) (1 + |Du(p)|^2) \le 1.$$
3. **Convex Forward Potential & Catenoid Benchmark (`Lem. convex-forward`):** Exact rational checks of quadratic potential convexity $\Psi(x) = \frac{1}{2}(|x-b|^2 + U(x)^2)$ and catenoid height--curvature ratio $u(r)\kappa(r) = \operatorname{arccosh}(r) \cdot r^{-2}$ vs $\nu(r) = \sqrt{1 - r^{-2}}$.
