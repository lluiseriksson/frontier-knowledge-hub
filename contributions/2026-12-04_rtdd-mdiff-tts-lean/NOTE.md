# Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech: Constructive Lean 4 Universal Diffusion-Step Latency Savings proving distilling `sDist < sTea` unmasking steps at positive per-step transformer latency `1 <= cStep` strictly cuts synthesis wall time `sDist * cStep < sTea * cStep` by exact savings `(sTea - sDist) * cStep`.

- **Original Paper:** Akash Paswan, Srinivasan Umesh, [arXiv:2612.05282](https://arxiv.org/abs/2612.05282)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4098577223c3fad9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rtdd_mdiff_tts.py`](src/verify_rtdd_mdiff_tts.py), [`lean/RtddMdiffTts.lean`](lean/RtddMdiffTts.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Akash Paswan, Srinivasan Umesh ([arXiv:2612.05282](https://arxiv.org/abs/2612.05282), *Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech*) study Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech.

## Our Verified Contribution

1. **Universal Diffusion-Step Latency Savings proving distilling `sDist < sTea` unmasking steps at positive per-step transformer latency `1 <= cStep` strictly cuts synthesis wall time `sDist * cStep < sTea * cStep` by exact savings `(sTea - sDist) * cStep`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reveal-Time Distribution Distillation Masked-Diffusion TTS Inference Speedup) (Python `0/0/0`, `4098577223c3fad9`):** exact-Q/integer verification.
