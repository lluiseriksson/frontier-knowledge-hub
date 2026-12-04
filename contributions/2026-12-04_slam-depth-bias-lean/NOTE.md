# Metrically Biased, Visually Consistent: The Error Structure of Depth-Lifted Dynamic Points in Monocular-Inertial SLAM: Constructive Lean 4 Universal metric-scale bias law proving an overestimated depth-scale factor (`sTrue <= sEst`) induces exact linear metric drift `(sEst - sTrue) * z = sEst * z - sTrue * z` along any visual ray depth `z`

- **Original Paper:** Marco Giberna, Miguel Fernandez-Cortizas, Jose Luis Sanchez-Lopez, Holger Voos, [arXiv:2612.01853](https://arxiv.org/abs/2612.01853)
- **Date (UTC):** 2026-12-04T09:44:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7375bafdb298aca2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_slam_depth_bias.py`](src/verify_slam_depth_bias.py), [`lean/SlamDepthBias.lean`](lean/SlamDepthBias.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marco Giberna, Miguel Fernandez-Cortizas, Jose Luis Sanchez-Lopez, Holger Voos ([arXiv:2612.01853](https://arxiv.org/abs/2612.01853), *Metrically Biased, Visually Consistent: The Error Structure of Depth-Lifted Dynamic Points in Monocular-Inertial SLAM*) study Metrically Biased, Visually Consistent: The Error Structure of Depth-Lifted Dynamic Points in Monocular-Inertial SLAM.

## Our Verified Contribution

1. **Universal metric-scale bias law proving an overestimated depth-scale factor (`sTrue <= sEst`) induces exact linear metric drift `(sEst - sTrue) * z = sEst * z - sTrue * z` along any visual ray depth `z` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Monocular-Inertial SLAM Depth-Lifted Scale-Bias Identity) (Python `0/0/0`, `7375bafdb298aca2`):** exact-Q/integer verification.
