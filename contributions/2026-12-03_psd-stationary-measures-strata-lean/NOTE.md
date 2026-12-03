# Quantitative Stratifications of PSD Matrix-Valued Stationary Measures: Constructive Lean 4 Universal 2x2 PSD Trace-Determinant Isotropy Identity (Tr M)^2 - 4 det(M) = (a-c)^2 + 4b^2 >= 0, Strata Codimension Hierarchy & Zero-Axiom [] Rank-1 Kernel

- **Original Paper:** Chang-Yu Guo, Zhao-Min Sun, [arXiv:2612.04155](https://arxiv.org/abs/2612.04155)
- **Date (UTC):** 2026-12-03T11:43:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1b9e5737ea4dfba0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_psd_stationary_measures_strata.py`](src/verify_psd_stationary_measures_strata.py), [`lean/PSDStationaryMeasuresStrata.lean`](lean/PSDStationaryMeasuresStrata.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chang-Yu Guo and Zhao-Min Sun ([arXiv:2612.04155](https://arxiv.org/abs/2612.04155), *Quantitative stratifications of stationary measures and geometric applications*) establish quantitative stratification and sharp Minkowski estimates for positive-semidefinite matrix-valued stationary `p`-measures.

## Our Verified Contribution

1. **Universal `2x2` Symmetric PSD Trace-Determinant Isotropy Identity `(Tr M)^2 - 4 * det(M) = (a - c)^2 + 4 * b^2 >= 0` (`4 det <= (Tr)^2`, equality iff isotropic `lambda * I`), Universal Quantitative Strata Codimension Hierarchy `0 <= n - k2 <= n - k1 <= n` & Zero-Axiom `[]` Isotropic-vs-Rank-1 Stratum Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact PSD eigenvalue-spread and strata codimension bounds.
2. **4-Matrix PSD Stratum Classification (Isotropic, Rank-1 Singular, Anisotropic PD) & `n = 4` Codimension Monotonicity Audit (Python `0/0/0`):** certifies exact discriminant and rank strata.
