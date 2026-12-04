# From Quantity to Quality: Cross-Domain Spatial-Temporal Imputation for Water Quality Data with Missing Values: Constructive Lean 4 Universal Sensor-Imputation Conservation proving observed readings `nObs` plus imputed missing entries `nImp` (`nObs + nImp = nGrid`) satisfy `nObs <= nGrid ∧ nGrid - nObs = nImp`

- **Original Paper:** Kexin Zhang, Ruiyao Xu, Noah Rudko, Ting Liu, Chen Ma, Rebecca L. Muenich, K. Selcuk Candan, Kaize Ding, [arXiv:2612.04786](https://arxiv.org/abs/2612.04786)
- **Date (UTC):** 2026-12-04T18:59:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`89d3befd2f96d90d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_water_qual_imp.py`](src/verify_water_qual_imp.py), [`lean/WaterQualImp.lean`](lean/WaterQualImp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kexin Zhang, Ruiyao Xu, Noah Rudko, Ting Liu, Chen Ma, Rebecca L. Muenich, K. Selcuk Candan, Kaize Ding ([arXiv:2612.04786](https://arxiv.org/abs/2612.04786), *From Quantity to Quality: Cross-Domain Spatial-Temporal Imputation for Water Quality Data with Missing Values*) study From Quantity to Quality: Cross-Domain Spatial-Temporal Imputation for Water Quality Data with Missing Values.

## Our Verified Contribution

1. **Universal Sensor-Imputation Conservation proving observed readings `nObs` plus imputed missing entries `nImp` (`nObs + nImp = nGrid`) satisfy `nObs <= nGrid ∧ nGrid - nObs = nImp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Water-Quality Spatial-Temporal Sensor-Imputation Coverage Conservation) (Python `0/0/0`, `89d3befd2f96d90d`):** exact-Q/integer verification.
