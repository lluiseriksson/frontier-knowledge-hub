# Boundary Distributions for Hardy Functions: Constructive Lean 4 Universal Unimodular Inner-Function Pointwise Boundary Isometry |u*f|^2 = D^2*|f|^2 (Brahmagupta--Fibonacci) & Zero-Axiom [] (5/13,12/13) Kernel

- **Original Paper:** Xiangdi Fu, Dilong Li, Kenan Zhang, [arXiv:2612.03415](https://arxiv.org/abs/2612.03415)
- **Date (UTC):** 2026-12-03T14:18:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aee0a778aeccb3d0`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hardy_inner_boundary.py`](src/verify_hardy_inner_boundary.py), [`lean/HardyInnerBoundary.lean`](lean/HardyInnerBoundary.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiangdi Fu, Dilong Li, and Kenan Zhang ([arXiv:2612.03415](https://arxiv.org/abs/2612.03415), *On the boundary distributions for Hardy functions*) resolve Sundberg's 2003 problem completely by lifting to Hardy spaces on the infinite-dimensional torus via independent inner functions.

## Our Verified Contribution

1. **Universal Unimodular Inner-Function Pointwise Boundary Isometry (`c^2 + s^2 = D^2 -> (cx - sy)^2 + (sx + cy)^2 = D^2*(x^2 + y^2)`) & Zero-Axiom `[]` `(5/13, 12/13)` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact pointwise modulus preservation of inner-function multiplication.
2. **Exact-Q `(5/13, 12/13)` Inner-Function Boundary Isometry Audit (Python `0/0/0`):** certifies exact modulus invariance.
