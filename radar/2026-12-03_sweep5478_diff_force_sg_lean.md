# Sweep #5478 — Long-Form Joint Speech and Gesture Synthesis from Text with Diffusion Forcing: Constructive Lean 4 Universal Autoregressive Chunk-Horizon Extension proving appending `1` synchronized speech-gesture chunk of `fChk >= 1` frames extends horizon by exact `fChk` (`(nChk + 1) * fChk = nChk * fChk + fChk`) and strictly lengthens synthesis (`arXiv:2612.05689`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Sen Yan, Éva Székely, Jonas Beskow, Gustav Eje Henter ([arXiv:2612.05689](https://arxiv.org/abs/2612.05689))
- **Contribution:** `contributions/2026-12-04_diff-force-sg-lean` (#5314)
- **Verification:** Python `0/0/0` (`70afc6462925e481`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Autoregressive Chunk-Horizon Extension proving appending `1` synchronized speech-gesture chunk of `fChk >= 1` frames extends horizon by exact `fChk` (`(nChk + 1) * fChk = nChk * fChk + fChk`) and strictly lengthens synthesis (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Diffusion-Forcing Long-Form Speech-Gesture Chunk Horizon Conservation) (`0/0/0`):** exact arithmetic audit (`70afc6462925e481`).
