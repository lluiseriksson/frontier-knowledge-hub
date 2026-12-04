# Noise Disentanglement via Cross-Reconstruction for Noise-Robust Speaker Verification: Constructive Lean 4 Universal additive cross-reconstruction conservation (`(s1 + n2) + (s2 + n1) = (s1 + n1) + (s2 + n2)`) and exact noise-invariant speaker contrast `(s1 + n2) - (s2 + n2) = s1 - s2`

- **Original Paper:** Chong-Xin Gan, Youzhi Tu, Zhe Li, Zezhong Jin, Lishi Zuo, Man-Wai Mak, [arXiv:2612.01910](https://arxiv.org/abs/2612.01910)
- **Date (UTC):** 2026-12-04T02:34:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`50abb10488921ed9`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_speaker_noise_xrecon.py`](src/verify_speaker_noise_xrecon.py), [`lean/SpeakerNoiseXrecon.lean`](lean/SpeakerNoiseXrecon.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chong-Xin Gan, Youzhi Tu, Zhe Li, Zezhong Jin, Lishi Zuo, Man-Wai Mak ([arXiv:2612.01910](https://arxiv.org/abs/2612.01910), *Noise Disentanglement via Cross-Reconstruction for Noise-Robust Speaker Verification*) study Noise Disentanglement via Cross-Reconstruction for Noise-Robust Speaker Verification.

## Our Verified Contribution

1. **Universal additive cross-reconstruction conservation (`(s1 + n2) + (s2 + n1) = (s1 + n1) + (s2 + n2)`) and exact noise-invariant speaker contrast `(s1 + n2) - (s2 + n2) = s1 - s2` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Noise Disentanglement Cross-Reconstruction Conservation Laws) (Python `0/0/0`, `50abb10488921ed9`):** exact-Q/integer verification.
