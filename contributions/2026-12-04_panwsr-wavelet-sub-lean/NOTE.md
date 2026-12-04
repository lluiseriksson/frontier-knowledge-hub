# PanWSR: Frequency Conditioned Wavelet Scale Recurrent Fusion for Pansharpening: Constructive Lean 4 Universal 2D-DWT coefficient conservation proving splitting a `(2 * H) x (2 * W)` image into LL, LH, HL, and HH quarter-size wavelet subbands preserves exact sample count (`4 * (H * W) = (2 * H) * (2 * W)`)

- **Original Paper:** Jiancheng Wang, Wei Wang, Lipu Peng, Yannan Chen, Sicheng Zhang, Cong Wang, [arXiv:2612.00786](https://arxiv.org/abs/2612.00786)
- **Date (UTC):** 2026-12-04T12:05:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`af3f8aad2625f7e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_panwsr_wavelet_sub.py`](src/verify_panwsr_wavelet_sub.py), [`lean/PanwsrWaveletSub.lean`](lean/PanwsrWaveletSub.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiancheng Wang, Wei Wang, Lipu Peng, Yannan Chen, Sicheng Zhang, Cong Wang ([arXiv:2612.00786](https://arxiv.org/abs/2612.00786), *PanWSR: Frequency Conditioned Wavelet Scale Recurrent Fusion for Pansharpening*) study PanWSR: Frequency Conditioned Wavelet Scale Recurrent Fusion for Pansharpening.

## Our Verified Contribution

1. **Universal 2D-DWT coefficient conservation proving splitting a `(2 * H) x (2 * W)` image into LL, LH, HL, and HH quarter-size wavelet subbands preserves exact sample count (`4 * (H * W) = (2 * H) * (2 * W)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PanWSR 2D-Wavelet Four-Subband Coefficient Conservation) (Python `0/0/0`, `af3f8aad2625f7e8`):** exact-Q/integer verification.
