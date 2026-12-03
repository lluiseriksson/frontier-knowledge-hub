# Goeritz Matrices & Knot Concordance: Constructive Lean 4 Universal Metabolic Slice Form Theorem, Shear Congruence Determinant Invariance & Zero-Axiom [] Stevedore 6_1 Kernel

- **Original Paper:** Charles Livingston, [arXiv:2612.03941](https://arxiv.org/abs/2612.03941)
- **Date (UTC):** 2026-12-03T10:29:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6e06b10923372963`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_goeritz_knot_concordance.py`](src/verify_goeritz_knot_concordance.py), [`lean/GoeritzKnotConcordance.lean`](lean/GoeritzKnotConcordance.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Charles Livingston ([arXiv:2612.03941](https://arxiv.org/abs/2612.03941), *Goeritz matrices and knot concordance*) develops Goeritz-matrix obstructions and metabolic criteria for algebraic and smooth knot concordance.

## Our Verified Contribution

1. **Universal Metabolic Slice Goeritz Form Theorem (`det = -d^2`, Isotropic `(1,1)`), Universal `SL_2(Z)` Shear Congruence Determinant Invariance & Zero-Axiom `[]` Stevedore `6_1` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that `K # -K` Goeritz forms `diag(d, -d)` have perfect-square `|det| = d^2` and isotropic vector `(1, 1)`, proves `det(P^T G P) = det(G)` under all shears, and certifies stevedore `6_1` Goeritz isotropy `(2, 1)` and Fox-Milnor `|Delta(-1)| = 9 = 3^2` with zero axioms.
2. **Goeritz Determinants (`4_1, 6_1, 3_1#-3_1`), Slice vs Non-Slice Anisotropy & 15-Pair `SL_2(Z)` Congruence Audit (Python `0/0/0`):** certifies exact isotropy of `6_1` vs anisotropy of figure-eight `4_1`.
