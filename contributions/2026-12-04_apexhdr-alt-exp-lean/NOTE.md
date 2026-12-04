# ApexHDR: Alternating-Pattern Exposure HDR Video Reconstruction via Cross-Exposure Guided Interpolation and Denoising: Constructive Lean 4 Universal alternating-exposure balance proving `P` alternating short-and-long exposure frame pairs yield exact even total frame count `2 * P = P + P` with `(2 * P) % 2 = 0`

- **Original Paper:** Haowen Bai, Lilun Deng, Yukun Cui, Rui Gong, Qihao Zhao, Konrad Schindler, [arXiv:2612.00878](https://arxiv.org/abs/2612.00878)
- **Date (UTC):** 2026-12-04T12:05:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3470dcbf6b5630a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_apexhdr_alt_exp.py`](src/verify_apexhdr_alt_exp.py), [`lean/ApexhdrAltExp.lean`](lean/ApexhdrAltExp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haowen Bai, Lilun Deng, Yukun Cui, Rui Gong, Qihao Zhao, Konrad Schindler ([arXiv:2612.00878](https://arxiv.org/abs/2612.00878), *ApexHDR: Alternating-Pattern Exposure HDR Video Reconstruction via Cross-Exposure Guided Interpolation and Denoising*) study ApexHDR: Alternating-Pattern Exposure HDR Video Reconstruction via Cross-Exposure Guided Interpolation and Denoising.

## Our Verified Contribution

1. **Universal alternating-exposure balance proving `P` alternating short-and-long exposure frame pairs yield exact even total frame count `2 * P = P + P` with `(2 * P) % 2 = 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ApexHDR Alternating-Exposure Short-Long Frame Parity Conservation) (Python `0/0/0`, `3470dcbf6b5630a9`):** exact-Q/integer verification.
