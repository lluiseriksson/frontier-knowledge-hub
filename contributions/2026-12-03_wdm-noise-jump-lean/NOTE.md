# Normalized WDM Inference for Gravitational-Wave Data with Noise Power Jumps Across Gaps: Constructive Lean 4 Universal Piecewise-Whitened Inverse-Variance SNR Strict-Gain Theorem Over Uniform Noise Floor

- **Original Paper:** Jian-Ming Yan, Zong-Kuan Guo, [arXiv:2612.03307](https://arxiv.org/abs/2612.03307)
- **Date (UTC):** 2026-12-03T21:00:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b92d4f04bd34f604`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wdm_noise_jump.py`](src/verify_wdm_noise_jump.py), [`lean/WdmNoiseJump.lean`](lean/WdmNoiseJump.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jian-Ming Yan, Zong-Kuan Guo ([arXiv:2612.03307](https://arxiv.org/abs/2612.03307), *Normalized WDM Inference for Gravitational-Wave Data with Noise Power Jumps Across Gaps*) normalize Wilson-Daubechies-Meyer wavelet representations across data gaps with abrupt instrumental noise-power jumps.

## Our Verified Contribution

1. **Universal Piecewise-Whitened Inverse-Variance SNR Strict-Gain Theorem Over Uniform Noise Floor (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Segment Whitening & SNR Dominance Audit (Python `0/0/0`, `b92d4f04bd34f604`):** exact-Q/integer verification.
