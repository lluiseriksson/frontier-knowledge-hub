# Gated Fusion of DINOv3 and Radiomics for Clear Cell Renal Carcinoma Classification: Constructive Lean 4 Universal Convex Gated-Fusion Envelope proving for gate `g <= G`, the fused DINOv3+radiomics score `g * s1 + (G - g) * s2` is sandwiched between `G * min s1 s2` and `G * max s1 s2`

- **Original Paper:** Yuan Liang, Sourav Bhattacharjee, Abraham Campbell, [arXiv:2612.05576](https://arxiv.org/abs/2612.05576)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d3d904f245525784`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dinov3_rad_ccrcc.py`](src/verify_dinov3_rad_ccrcc.py), [`lean/Dinov3RadCcrcc.lean`](lean/Dinov3RadCcrcc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuan Liang, Sourav Bhattacharjee, Abraham Campbell ([arXiv:2612.05576](https://arxiv.org/abs/2612.05576), *Gated Fusion of DINOv3 and Radiomics for Clear Cell Renal Carcinoma Classification*) study Gated Fusion of DINOv3 and Radiomics for Clear Cell Renal Carcinoma Classification.

## Our Verified Contribution

1. **Universal Convex Gated-Fusion Envelope proving for gate `g <= G`, the fused DINOv3+radiomics score `g * s1 + (G - g) * s2` is sandwiched between `G * min s1 s2` and `G * max s1 s2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DINOv3-Radiomics Convex Gated Fusion Sandwich Bound) (Python `0/0/0`, `d3d904f245525784`):** exact-Q/integer verification.
