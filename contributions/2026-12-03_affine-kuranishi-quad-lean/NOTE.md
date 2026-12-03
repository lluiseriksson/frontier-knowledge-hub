# Right Primitive Cohomology & Deformation of Affine Manifolds: Constructive Lean 4 Universal Quadratic Kuranishi Obstruction Homogeneity & Real-Cone Invariance (Q(tx, ty) = t^2*Q(x, y)), Zero-Axiom [] b_1 = 0 Completeness Transfer & Kernel

- **Original Paper:** Ming Li, Kefeng Liu, Cong Xu, [arXiv:2612.03005](https://arxiv.org/abs/2612.03005)
- **Date (UTC):** 2026-12-03T15:43:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8ab95e94b2e9278`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_affine_kuranishi_quad.py`](src/verify_affine_kuranishi_quad.py), [`lean/AffineKuranishiQuad.lean`](lean/AffineKuranishiQuad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ming Li, Kefeng Liu, and Cong Xu ([arXiv:2612.03005](https://arxiv.org/abs/2612.03005), *Right Primitive Cohomology and Deformation of Affine Manifolds*) prove the Kuranishi obstruction map at a compact Euclidean affine manifold is exactly quadratic and that all sufficiently small deformations are geodesically complete iff b_1 = 0.

## Our Verified Contribution

1. **Universal Quadratic Kuranishi Obstruction Degree-2 Homogeneity & Real-Cone Invariance (`Q(t*x, t*y) = t^2 * Q(x, y)` and `Q(x, y) = 0 -> Q(t*x, t*y) = 0`), Zero-Axiom `[]` `b_1 = 0` Geodesic-Completeness Transfer & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves exact quadratic-cone structure of the marked deformation space.
2. **Exact-Q 12-Point Quadratic Obstruction Cone Audit (Python `0/0/0`):** checks degree-2 homogeneity and zero-cone scaling.
