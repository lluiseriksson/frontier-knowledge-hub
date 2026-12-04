# Finite Element Modeling of Gliomas from Multimodal MRI for Biomechanical Analysis: Constructive Lean 4 Universal linear-elastic strain-energy monotonicity proving stiffer tumor modulus (`e1 <= e2`) stores `>=` strain energy (`e1 * eps^2 <= e2 * eps^2`) and doubling strain quadruples stored energy (`e * (2*eps)^2 = 4 * (e * eps^2)`)

- **Original Paper:** Enamul H. Bhuiyan, Md Mazder Rahman, [arXiv:2612.04068](https://arxiv.org/abs/2612.04068)
- **Date (UTC):** 2026-12-04T02:34:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`328fe07b5c92d445`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_glioma_fem_elastic.py`](src/verify_glioma_fem_elastic.py), [`lean/GliomaFemElastic.lean`](lean/GliomaFemElastic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Enamul H. Bhuiyan, Md Mazder Rahman ([arXiv:2612.04068](https://arxiv.org/abs/2612.04068), *Finite Element Modeling of Gliomas from Multimodal MRI for Biomechanical Analysis*) study Finite Element Modeling of Gliomas from Multimodal MRI for Biomechanical Analysis.

## Our Verified Contribution

1. **Universal linear-elastic strain-energy monotonicity proving stiffer tumor modulus (`e1 <= e2`) stores `>=` strain energy (`e1 * eps^2 <= e2 * eps^2`) and doubling strain quadruples stored energy (`e * (2*eps)^2 = 4 * (e * eps^2)`) (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Glioma Biomechanical FEM Elastic Strain Energy Stiffness Monotonicity) (Python `0/0/0`, `328fe07b5c92d445`):** exact-Q/integer verification.
