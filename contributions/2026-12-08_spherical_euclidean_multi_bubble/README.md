# Spherical and Euclidean Multi-Bubble Problem: Critical Case (`arXiv:2612.11573`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of critical $q$-cluster multi-bubbles in $\mathbb{S}^n$ and $\mathbb{R}^n$ ($2 \le q \le n + 2$, arXiv:2612.11573):

- Exact radial Euclidean Laplacian coefficients $\alpha(\alpha + 2n - 2) = -(n-1)^2 < 0$ at conformal weight $\alpha = 1 - n$ in $\mathbb{R}^{2n}$.
- Critical chamber bound $2 \le q \le n + 2$, coarea coordinate-cut bounds $\varepsilon / \delta$, and volume-splitting contact rigidity.

## Files
- `verify_spherical_euclidean_multi_bubble.py` — pure-stdlib zero-float verifier.
- `lean/SphericalEuclideanMultiBubble.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
