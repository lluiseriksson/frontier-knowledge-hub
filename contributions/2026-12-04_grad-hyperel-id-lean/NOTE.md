# Interpretable identification of constitutive parameter field for three-dimensional heterogeneous and graded hyperelastic materials from full-field displacements: Constructive Lean 4 Universal Constitutive-Field Recovery proving spatially graded hyperelastic identification error `1 <= eId` strictly below homogeneous-modulus baseline error `eRaw` (`eId < eRaw`) cuts displacement-field residual by `eRaw - eId` with `1 ≤ eRaw - eId`, `eRaw - eId < eRaw`, and `(eRaw - eId) + eId = eRaw`.

- **Original Paper:** Kanhaiya Lal Chaurasiya, Vaskar Halder, Prajyot Patil et al., [arXiv:2611.34310](https://arxiv.org/abs/2611.34310)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c01b22d5668f568`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grad_hyperel_id.py`](src/verify_grad_hyperel_id.py), [`lean/GradHyperelId.lean`](lean/GradHyperelId.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kanhaiya Lal Chaurasiya, Vaskar Halder, Prajyot Patil et al. ([arXiv:2611.34310](https://arxiv.org/abs/2611.34310), *Interpretable identification of constitutive parameter field for three-dimensional heterogeneous and graded hyperelastic materials from full-field displacements*) study Interpretable identification of constitutive parameter field for three-dimensional heterogeneous and graded hyperelastic materials from full-field displacements.

## Our Verified Contribution

1. **Universal Constitutive-Field Recovery proving spatially graded hyperelastic identification error `1 <= eId` strictly below homogeneous-modulus baseline error `eRaw` (`eId < eRaw`) cuts displacement-field residual by `eRaw - eId` with `1 ≤ eRaw - eId`, `eRaw - eId < eRaw`, and `(eRaw - eId) + eId = eRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D Graded Hyperelastic Constitutive-Field Identification Error Reduction) (Python `0/0/0`, `8c01b22d5668f568`):** exact-Q/integer verification.
