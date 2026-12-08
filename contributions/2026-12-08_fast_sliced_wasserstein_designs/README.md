# Fast Approximation of Sliced Wasserstein Distances (`arXiv:2612.11511`)

Pure-stdlib exact $\mathbb{Q}(\phi)$ and integer spherical 5-design verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of polyhedral cubature estimators for Sliced Wasserstein distances (arXiv:2612.11511):

- Exact $\mathbb{Z}[\phi]$-algebraic proof that the 6 icosahedral lines on $\mathbb{S}^2$ form a spherical 5-design.
- Exact integer proof that the 28 lines of the 56-vertex $E_7$ Gosset polytope in $\mathbb{S}^6 \subset \{x \in \mathbb{R}^8 : \sum x_i = 0\}$ satisfy 2nd- and 4th-moment isotropy ($\frac{24}{7}\|x\|^2$ and $\frac{576}{21}\|x\|^4$).

## Files
- `verify_fast_sliced_wasserstein_designs.py` — pure-stdlib exact $\mathbb{Q}(\phi)$ & Gosset $E_7$ 5-design verifier.
- `lean/FastSlicedWassersteinDesigns.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
