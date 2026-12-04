# DStyle: Reference-Guided Transfer of Real-World Acoustic Conditions for Robust Speech Processing: Constructive Lean 4 Universal acoustic gain-invariance identity proving uniform microphone gain `g` preserves exact signal-to-noise power ratio (`(g*s)^2 * n^2 = s^2 * (g*n)^2`)

- **Original Paper:** Jinming Zhang, Haoyang Li, Wei Rao, Eng Siong Chng, Haizhou Li, [arXiv:2612.01480](https://arxiv.org/abs/2612.01480)
- **Date (UTC):** 2026-12-04T02:34:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b0dffa91b0c27048`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dstyle_snr_scale.py`](src/verify_dstyle_snr_scale.py), [`lean/DstyleSnrScale.lean`](lean/DstyleSnrScale.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinming Zhang, Haoyang Li, Wei Rao, Eng Siong Chng, Haizhou Li ([arXiv:2612.01480](https://arxiv.org/abs/2612.01480), *DStyle: Reference-Guided Transfer of Real-World Acoustic Conditions for Robust Speech Processing*) study DStyle: Reference-Guided Transfer of Real-World Acoustic Conditions for Robust Speech Processing.

## Our Verified Contribution

1. **Universal acoustic gain-invariance identity proving uniform microphone gain `g` preserves exact signal-to-noise power ratio (`(g*s)^2 * n^2 = s^2 * (g*n)^2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DStyle Acoustic Style Transfer Uniform-Gain Power SNR Invariance) (Python `0/0/0`, `b0dffa91b0c27048`):** exact-Q/integer verification.
