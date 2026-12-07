# Cycle 1429 — Subquadratic Borel Coloring via Ordered Affine Planes

- **arXiv ID**: `2612.06963` (`math.LO`)
- **Author**: Ruijun Wang
- **Title**: *A subquadratic bound for Borel coloring of digraphs of bounded out-degree*

## Key Mathematical Structure
1. **Asymmetric Musical-Chairs Coloring Reduction (`lem:color`)**: Given a proper Borel `k`-coloring and `N`-letter words `W_1, \dots, W_k`, bounded out-degree `\le n` transfers the coloring to the word alphabet whenever `n \, \sigma(W_i, W_j) < N` for all `i \neq j`, using the asymmetric subsequence quantity `\sigma`.
2. **Ordered Planes over `\mathbb{F}_p^3` (`lem:planes`)**: Sorting points of `P_{t,a} = \{(x, y, z) \in \mathbb{F}_p^3 : t^2 x + t y + z = a\}` by `K_t(x, y, z) = 2 t x + y` produces `B = p^2` words `V_{t,a}` of length `B` satisfying `K_t + K_s = 2d` on intersections, forcing `\mathrm{lcs}(V_{t,a}, V_{s,b}) \le 2` for distinct planes.
3. **Subquadratic Chromatic Bound (`thm:main`, `lem:runs`)**: Combining Bukh--Ma run-length words (`\mathrm{lcs}(T_i, T_j) \le M/B + 2M/H`) with ordered planes yields `u(n) \le C n^{3/2}` on a palette of size `p^3 = \Theta(n^{3/2})`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (exact `\mathbb{F}_p^3` plane word generation + DP `lcs` verification `<= 2` across all plane pairs for `p = 3, 5` + Bukh--Ma run check, zero float): [verify_borel_coloring_ordered_planes.py](verify_borel_coloring_ordered_planes.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [BorelColoringOrderedPlanes.lean](lean/BorelColoringOrderedPlanes.lean)
