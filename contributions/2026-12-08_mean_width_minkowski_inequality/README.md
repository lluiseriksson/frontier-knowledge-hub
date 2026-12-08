# Mean Width and the Minkowski Inequality for Closed Embedded Surfaces (`arXiv:2612.11337`)

- **Cycle:** `#1847` | **Contrib:** `#18358` | **Domain:** `math.DG` (Differential Geometry)
- **Paper:** *Mean width and the Minkowski inequality for closed embedded surfaces*, `arXiv:2612.11337`
- **Python Verifier:** [`verify_mean_width_minkowski_inequality.py`](./verify_mean_width_minkowski_inequality.py) (`python -W error`, zero-float exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/MeanWidthMinkowskiInequality.lean`](./lean/MeanWidthMinkowskiInequality.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Optimal Minkowski Inequality & Round-Sphere Equality:** For closed connected $C^{1,1}$ surfaces $\Sigma \subset \mathbb{R}^3$, $\int_\Sigma |H|\,d\mu \ge \sqrt{4\pi |\Sigma|}$ (and $\int_\Sigma H\,d\mu \ge \sqrt{4\pi |\Sigma|}$ when mean-convex $H \ge 0$), with equality iff $\Sigma$ is a single round sphere ($\pi^2$-factored exact rational identity $(\int H)^2 = 4\pi|\Sigma| = 16\pi^2 R^2$).
2. **Comparison Deficit Decomposition (`Prop. comparison`):** For $\Sigma = \partial\Omega$, $K = \operatorname{conv}\Sigma$, and $S$ the strictly outward-minimizing hull boundary,
   $$\left(\int_\Sigma |H|\,d\mu\right)^2 - 4\pi|\Sigma| \ge \left(\int_{\Sigma\setminus S} |H|\,d\mu\right)^2 + W(K)^2 - 4\pi P(K),$$
   linking interior non-hull total mean curvature to the convex-hull mean-width perimeter deficit $W(K)^2 - 4\pi P(K) \ge 0$.
3. **Exact Polyhedral/Ellipsoidal Rational Benchmarks:** Verified for round-sphere $\pi$-polynomial invariants, rectangular-prism convex hulls ($W = 4\pi(a+b+c)/2$ normalization factor vs $P = 2(ab+bc+ca)$), and outward-minimizing deficit gaps.
