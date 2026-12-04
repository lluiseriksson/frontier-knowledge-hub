# Not All Noise Is Harmful: Towards Perception-Aware and Controllable Joint RAW Image Denoising and Demosaicing: Constructive Lean 4 Universal Bayer-RGGB packing identity proving packing a `(2 * H) x (2 * W)` raw sensor mosaic into 4 half-resolution RGGB channels conserves exact sample count (`(2 * H) * (2 * W) = 4 * (H * W)`)

- **Original Paper:** Qianjun Huang, Qingguo Liu, Hui Zeng, Kai Zhang, Jian Yang, [arXiv:2612.01004](https://arxiv.org/abs/2612.01004)
- **Date (UTC):** 2026-12-04T12:05:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`829831b5137eeeeb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_raw_denoise_bayer.py`](src/verify_raw_denoise_bayer.py), [`lean/RawDenoiseBayer.lean`](lean/RawDenoiseBayer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qianjun Huang, Qingguo Liu, Hui Zeng, Kai Zhang, Jian Yang ([arXiv:2612.01004](https://arxiv.org/abs/2612.01004), *Not All Noise Is Harmful: Towards Perception-Aware and Controllable Joint RAW Image Denoising and Demosaicing*) study Not All Noise Is Harmful: Towards Perception-Aware and Controllable Joint RAW Image Denoising and Demosaicing.

## Our Verified Contribution

1. **Universal Bayer-RGGB packing identity proving packing a `(2 * H) x (2 * W)` raw sensor mosaic into 4 half-resolution RGGB channels conserves exact sample count (`(2 * H) * (2 * W) = 4 * (H * W)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Joint RAW Bayer-RGGB 2x2 Mosaic Packing Conservation) (Python `0/0/0`, `829831b5137eeeeb`):** exact-Q/integer verification.
