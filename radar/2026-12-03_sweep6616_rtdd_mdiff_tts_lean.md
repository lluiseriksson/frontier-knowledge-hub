# Sweep #6616 — Reveal Time Distribution Distillation: Accelerating Masked Diffusion Text to Speech: Constructive Lean 4 Universal Diffusion-Step Latency Savings proving distilling `sDist < sTea` unmasking steps at positive per-step transformer latency `1 <= cStep` strictly cuts synthesis wall time `sDist * cStep < sTea * cStep` by exact savings `(sTea - sDist) * cStep`. (`arXiv:2612.05282`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Akash Paswan, Srinivasan Umesh ([arXiv:2612.05282](https://arxiv.org/abs/2612.05282))
- **Contribution:** `contributions/2026-12-04_rtdd-mdiff-tts-lean` (#6355)
- **Verification:** Python `0/0/0` (`4098577223c3fad9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Diffusion-Step Latency Savings proving distilling `sDist < sTea` unmasking steps at positive per-step transformer latency `1 <= cStep` strictly cuts synthesis wall time `sDist * cStep < sTea * cStep` by exact savings `(sTea - sDist) * cStep`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Reveal-Time Distribution Distillation Masked-Diffusion TTS Inference Speedup) (`0/0/0`):** exact arithmetic audit (`4098577223c3fad9`).
