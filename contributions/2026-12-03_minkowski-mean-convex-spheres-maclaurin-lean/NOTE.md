# Minkowski Inequality for Mean-Convex Spheres: Constructive Lean 4 Universal 2D & 3D Maclaurin-Newton Sum-of-Squares Curvature Inequalities & Zero-Axiom [] Round-Sphere Saturation Kernel

- **Original Paper:** Junfang Li, Xiaolong Li, [arXiv:2612.04335](https://arxiv.org/abs/2612.04335)
- **Date (UTC):** 2026-12-03T10:29:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1aabdee8395d5cf4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_minkowski_mean_convex_spheres.py`](src/verify_minkowski_mean_convex_spheres.py), [`lean/MinkowskiMeanConvexSpheres.lean`](lean/MinkowskiMeanConvexSpheres.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junfang Li and Xiaolong Li ([arXiv:2612.04335](https://arxiv.org/abs/2612.04335), *Minkowski inequality for mean-convex spheres*) establish the sharp geometric Minkowski inequality for mean-convex embedded spheres via curvature flow / monotonicity methods.

## Our Verified Contribution

1. **Universal 2D Maclaurin-Newton Umbilical Inequality `H^2 - 4K = (k1 - k2)^2 >= 0`, Universal 3D Maclaurin Sum-of-Squares `2*(k1+k2+k3)^2 - 6*sigma_2 = sum (k_i - k_j)^2 >= 0` & Zero-Axiom `[]` Round-Sphere Saturation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact umbilical rigidity excess in 2D and 3D and certifies round-sphere Minkowski equality `(8R)^2 = 16*(4R^2)` with zero axioms.
2. **121-Pair 2D Maclaurin, 21-Radius Round-Sphere Minkowski/Willmore Saturation & 343-Triple 3D Maclaurin Audit (Python `0/0/0`):** certifies exact saturation on round spheres and strict non-umbilical excess.
