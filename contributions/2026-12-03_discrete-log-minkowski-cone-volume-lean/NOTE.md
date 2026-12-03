# Discrete Logarithmic Minkowski Problem: Constructive Lean 4 Universal Triangle Minkowski Closure & Cone-Volume = Shoelace Area Identity, Translation Invariance & Zero-Axiom [] 3-4-5 Kernel

- **Original Paper:** Ai-Jun Li, Qingzhong Huang, [arXiv:2612.03414](https://arxiv.org/abs/2612.03414)
- **Date (UTC):** 2026-12-03T11:43:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d52ffe46298dc59`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_discrete_log_minkowski_cone_volume.py`](src/verify_discrete_log_minkowski_cone_volume.py), [`lean/DiscreteLogMinkowskiConeVolume.lean`](lean/DiscreteLogMinkowskiConeVolume.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ai-Jun Li and Qingzhong Huang ([arXiv:2612.03414](https://arxiv.org/abs/2612.03414), *The discrete logarithmic Minkowski problem for fractional affine area measures*) study the discrete logarithmic Minkowski problem and cone-volume measures for fractional affine areas.

## Our Verified Contribution

1. **Universal Triangle Minkowski Closure `sum u_i l_i = 0` & Cone-Volume = Shoelace Area Identity, Translation Invariance & Zero-Axiom `[]` `3-4-5` Triangle Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that discrete cone-volume measures sum to exact polytope area and are invariant under origin translation.
2. **Convex Polygon (Triangle, Square, Pentagon `2*Area=46`) Cone-Volume Closure, Translation & Subspace-Concentration Audit (Python `0/0/0`):** certifies exact Minkowski closure and subspace concentration bounds.
