# Lightweight 3D Medical Segmentation via Frequency Inductive Biases: Constructive Lean 4 Universal 3D Haar-wavelet bijection proving lossless 2x downsampling along all 3 spatial axes preserves exact scalar count `(2 * D) * (2 * H) * (2 * W) = 8 * (D * H * W)` across 8 frequency subbands

- **Original Paper:** Amir Hossein Saleknia, Alireza Kheyrkhah, Hyewon Jeong, Reza Azad, Ulas Bagci, Alaa Sulaiman, [arXiv:2612.03313](https://arxiv.org/abs/2612.03313)
- **Date (UTC):** 2026-12-04T04:51:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`382ec2757c90cef0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frequnet_3d_med.py`](src/verify_frequnet_3d_med.py), [`lean/Frequnet3dMed.lean`](lean/Frequnet3dMed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amir Hossein Saleknia, Alireza Kheyrkhah, Hyewon Jeong, Reza Azad, Ulas Bagci, Alaa Sulaiman ([arXiv:2612.03313](https://arxiv.org/abs/2612.03313), *Lightweight 3D Medical Segmentation via Frequency Inductive Biases*) study Lightweight 3D Medical Segmentation via Frequency Inductive Biases.

## Our Verified Contribution

1. **Universal 3D Haar-wavelet bijection proving lossless 2x downsampling along all 3 spatial axes preserves exact scalar count `(2 * D) * (2 * H) * (2 * W) = 8 * (D * H * W)` across 8 frequency subbands (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FreQUNet Lossless 3D Wavelet Downsampling Exact 8-Subband Volume Conservation) (Python `0/0/0`, `382ec2757c90cef0`):** exact-Q/integer verification.
