# Foresight-DDCM: Future Trajectory Guidance for Zero-Shot Diffusion-Based Image Compression: Constructive Lean 4 Universal foresight-vs-greedy dominance proving minimizing total trajectory cost `min(c1+f1, c2+f2)` never exceeds myopic greedy total cost and strictly improves when `c2 + f2 < c1 + f1`

- **Original Paper:** Xiangxu Wu, Haidi Huang, Hao Wang, Jiarun Song, Fuzheng Yang, [arXiv:2612.01787](https://arxiv.org/abs/2612.01787)
- **Date (UTC):** 2026-12-04T02:34:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`76283bee21eabdfc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_foresight_ddcm_bits.py`](src/verify_foresight_ddcm_bits.py), [`lean/ForesightDdcmBits.lean`](lean/ForesightDdcmBits.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiangxu Wu, Haidi Huang, Hao Wang, Jiarun Song, Fuzheng Yang ([arXiv:2612.01787](https://arxiv.org/abs/2612.01787), *Foresight-DDCM: Future Trajectory Guidance for Zero-Shot Diffusion-Based Image Compression*) study Foresight-DDCM: Future Trajectory Guidance for Zero-Shot Diffusion-Based Image Compression.

## Our Verified Contribution

1. **Universal foresight-vs-greedy dominance proving minimizing total trajectory cost `min(c1+f1, c2+f2)` never exceeds myopic greedy total cost and strictly improves when `c2 + f2 < c1 + f1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Foresight-DDCM Diffusion Codebook Bitrate and Trajectory-Guidance Optimality) (Python `0/0/0`, `76283bee21eabdfc`):** exact-Q/integer verification.
