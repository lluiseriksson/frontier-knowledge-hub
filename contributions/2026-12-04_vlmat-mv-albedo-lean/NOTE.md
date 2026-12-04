# VLMat: VLM-Guided Multi-View Material Estimation for Complex Scenes: Constructive Lean 4 Universal PBR energy conservation proving whenever diffuse reflectance `d` plus specular reflectance `s` stay within unit incident energy `E` (`d + s <= E`), absorbed energy `E - (d + s)` conserves `(d + s) + (E - (d + s)) = E`

- **Original Paper:** Hongyi Gao, Cong Wang, Gang Xu, Qi Wang, Zheng Dong, James Tompkin, [arXiv:2612.00713](https://arxiv.org/abs/2612.00713)
- **Date (UTC):** 2026-12-04T12:05:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4a3e32077bf8b522`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vlmat_mv_albedo.py`](src/verify_vlmat_mv_albedo.py), [`lean/VlmatMvAlbedo.lean`](lean/VlmatMvAlbedo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongyi Gao, Cong Wang, Gang Xu, Qi Wang, Zheng Dong, James Tompkin ([arXiv:2612.00713](https://arxiv.org/abs/2612.00713), *VLMat: VLM-Guided Multi-View Material Estimation for Complex Scenes*) study VLMat: VLM-Guided Multi-View Material Estimation for Complex Scenes.

## Our Verified Contribution

1. **Universal PBR energy conservation proving whenever diffuse reflectance `d` plus specular reflectance `s` stay within unit incident energy `E` (`d + s <= E`), absorbed energy `E - (d + s)` conserves `(d + s) + (E - (d + s)) = E` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VLMat Physically-Based Albedo-Specular Energy Conservation) (Python `0/0/0`, `4a3e32077bf8b522`):** exact-Q/integer verification.
