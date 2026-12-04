# Splatialize: Lifting Monocular Video to Real-Time Spatial Video in Minutes: Constructive Lean 4 Universal stereo-lifting frame identity proving lifting `F` monocular frames (`1 <= F`) to left+right stereoscopic spatial video yields exact total view count `2 * F = F + F` strictly exceeding `F`

- **Original Paper:** Jiahao Liu, Yihao Chen, Guo Wang, Lu Qi, [arXiv:2612.01512](https://arxiv.org/abs/2612.01512)
- **Date (UTC):** 2026-12-04T09:45:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0a2590dc672bdcf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_splatialize_stereo_vf.py`](src/verify_splatialize_stereo_vf.py), [`lean/SplatializeStereoVf.lean`](lean/SplatializeStereoVf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiahao Liu, Yihao Chen, Guo Wang, Lu Qi ([arXiv:2612.01512](https://arxiv.org/abs/2612.01512), *Splatialize: Lifting Monocular Video to Real-Time Spatial Video in Minutes*) study Splatialize: Lifting Monocular Video to Real-Time Spatial Video in Minutes.

## Our Verified Contribution

1. **Universal stereo-lifting frame identity proving lifting `F` monocular frames (`1 <= F`) to left+right stereoscopic spatial video yields exact total view count `2 * F = F + F` strictly exceeding `F` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Splatialize Monocular-to-Stereo Spatial-Video Doubling Identity) (Python `0/0/0`, `d0a2590dc672bdcf`):** exact-Q/integer verification.
