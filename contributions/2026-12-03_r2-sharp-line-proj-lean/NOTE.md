# Sharp Mixed-Norm Ranges of Orthogonal Line Projections in R^2: Constructive Lean 4 Universal 2D Orthogonal Projection Pythagorean Decomposition & Contraction (c*x + s*y)^2 + (c*y - s*x)^2 = D^2*(x^2 + y^2) & Zero-Axiom [] Kernel

- **Original Paper:** Guangzeng Yi, [arXiv:2612.02699](https://arxiv.org/abs/2612.02699)
- **Date (UTC):** 2026-12-03T14:18:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a71ad95532a31202`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_r2_sharp_line_proj.py`](src/verify_r2_sharp_line_proj.py), [`lean/R2SharpLineProj.lean`](lean/R2SharpLineProj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guangzeng Yi ([arXiv:2612.02699](https://arxiv.org/abs/2612.02699), *Sharp finite mixed-norm ranges of orthogonal line projections in R^2*) resolves the open endpoint case and characterizes all (p, q) for finite mixed-norm orthogonal line projections of t-Frostman measures in R^2.

## Our Verified Contribution

1. **Universal 2D Orthogonal Line-Projection Pythagorean Decomposition & Contraction (`c^2 + s^2 = D^2 -> (cx + sy)^2 + (cy - sx)^2 = D^2*(x^2 + y^2) ∧ (cx + sy)^2 <= D^2*(x^2 + y^2)`) & Zero-Axiom `[]` `(8/17, 15/17)` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact planar projection decomposition.
2. **Exact-Q `(8/17, 15/17)` Planar Orthogonal-Projection Audit (Python `0/0/0`):** confirms exact Pythagoras.
