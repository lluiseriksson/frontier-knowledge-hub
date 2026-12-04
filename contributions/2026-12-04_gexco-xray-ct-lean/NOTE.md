# GeXCo: Geometry-Aware World Model Conditioning for Biplanar X-ray-to-CT Reconstruction: Constructive Lean 4 Universal Biplanar Dose-Reduction Bound proving 2 orthogonal X-ray acquisitions strictly reduce cumulative radiation dose relative to any `nCt >= 3` projection CT scan at positive per-view dose `d >= 1`: `2 * d < nCt * d`

- **Original Paper:** Daniele Molino, Camillo Maria Caruso, Filippo Ruffini, Valerio Guarrasi, Paolo Soda, [arXiv:2612.05724](https://arxiv.org/abs/2612.05724)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`30f8ca3309cdd5cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gexco_xray_ct.py`](src/verify_gexco_xray_ct.py), [`lean/GexcoXrayCt.lean`](lean/GexcoXrayCt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniele Molino, Camillo Maria Caruso, Filippo Ruffini, Valerio Guarrasi, Paolo Soda ([arXiv:2612.05724](https://arxiv.org/abs/2612.05724), *GeXCo: Geometry-Aware World Model Conditioning for Biplanar X-ray-to-CT Reconstruction*) study GeXCo: Geometry-Aware World Model Conditioning for Biplanar X-ray-to-CT Reconstruction.

## Our Verified Contribution

1. **Universal Biplanar Dose-Reduction Bound proving 2 orthogonal X-ray acquisitions strictly reduce cumulative radiation dose relative to any `nCt >= 3` projection CT scan at positive per-view dose `d >= 1`: `2 * d < nCt * d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GeXCo Biplanar X-Ray vs Multi-Projection CT Radiation-Dose Savings) (Python `0/0/0`, `30f8ca3309cdd5cd`):** exact-Q/integer verification.
