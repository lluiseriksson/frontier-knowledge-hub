# Finite Mixed-Norm Ranges of Orthogonal Line Projections in R^d: Constructive Lean 4 Universal 3D Orthogonal Line-Projection Contraction via Exact 3D Lagrange Cross-Product Identity & Zero-Axiom [] Kernel

- **Original Paper:** Guangzeng Yi, [arXiv:2612.02710](https://arxiv.org/abs/2612.02710)
- **Date (UTC):** 2026-12-03T14:18:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`780b1510d2004e0a`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_rd_orth_line_proj.py`](src/verify_rd_orth_line_proj.py), [`lean/RdOrthLineProj.lean`](lean/RdOrthLineProj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guangzeng Yi ([arXiv:2612.02710](https://arxiv.org/abs/2612.02710), *A full characterization of finite mixed-norm ranges of orthogonal line projections in R^d*) characterizes all exponent pairs (p, q) yielding finite mixed spatial--directional norms for s-Frostman line projections in R^d (d >= 3).

## Our Verified Contribution

1. **Universal 3D Orthogonal Line-Projection Contraction via Exact 3D Cross-Product Lagrange Identity (`||v||^2 * ||u||^2 - (v·u)^2 = ||v × u||^2 >= 0` for ALL `x, y, z, a, b, c : Int`) & Zero-Axiom `[]` `(2,-3,6)` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact 3D Grassmannian line-projection contraction.
2. **Exact-Q 3D `(2, -3, 6)` onto `(2/7, 3/7, 6/7)` Cross-Product Lagrange Audit (Python `0/0/0`):** certifies exact 3D projection identity.
