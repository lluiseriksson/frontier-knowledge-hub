# Gram Matrices, Conjugations & Model Spaces: Constructive Lean 4 Zero-Axiom [] Universal Involution Bijectivity, Universal 2x2 Orthogonal Gram-Matrix Determinant Identity (det G)^2 = D^4 & Zero-Axiom [] Kernel

- **Original Paper:** Richard Rochberg, [arXiv:2612.02677](https://arxiv.org/abs/2612.02677)
- **Date (UTC):** 2026-12-03T14:18:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`af0dc308e463f0c9`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_model_space_conjugation.py`](src/verify_model_space_conjugation.py), [`lean/ModelSpaceConjugation.lean`](lean/ModelSpaceConjugation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Richard Rochberg ([arXiv:2612.02677](https://arxiv.org/abs/2612.02677), *Gram Matrices, Conjugations, Model Spaces, Projectivizations*) characterizes finite-dimensional model spaces by regular isometric conjugation involutions and equivalently complex-orthogonal Gram matrices.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Conjugation-Involution Bijectivity (`(∀ x, J(J x) = x) -> Injective J ∧ Surjective J`), Universal 2x2 Orthogonal Gram-Matrix Determinant-Square Identity (`(a*d - b*c)^2 = D^4`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively involution bijectivity and exact orthogonal Gram determinant.
2. **Exact-Q `(3/5, 4/5)` Orthogonal Gram-Matrix Audit (Python `0/0/0`):** verifies `G^T G = I_2` and `det^2 = 1`.
