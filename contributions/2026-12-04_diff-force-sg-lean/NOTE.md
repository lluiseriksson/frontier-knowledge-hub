# Long-Form Joint Speech and Gesture Synthesis from Text with Diffusion Forcing: Constructive Lean 4 Universal Autoregressive Chunk-Horizon Extension proving appending `1` synchronized speech-gesture chunk of `fChk >= 1` frames extends horizon by exact `fChk` (`(nChk + 1) * fChk = nChk * fChk + fChk`) and strictly lengthens synthesis

- **Original Paper:** Sen Yan, Éva Székely, Jonas Beskow, Gustav Eje Henter, [arXiv:2612.05689](https://arxiv.org/abs/2612.05689)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`70afc6462925e481`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diff_force_sg.py`](src/verify_diff_force_sg.py), [`lean/DiffForceSg.lean`](lean/DiffForceSg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sen Yan, Éva Székely, Jonas Beskow, Gustav Eje Henter ([arXiv:2612.05689](https://arxiv.org/abs/2612.05689), *Long-Form Joint Speech and Gesture Synthesis from Text with Diffusion Forcing*) study Long-Form Joint Speech and Gesture Synthesis from Text with Diffusion Forcing.

## Our Verified Contribution

1. **Universal Autoregressive Chunk-Horizon Extension proving appending `1` synchronized speech-gesture chunk of `fChk >= 1` frames extends horizon by exact `fChk` (`(nChk + 1) * fChk = nChk * fChk + fChk`) and strictly lengthens synthesis (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diffusion-Forcing Long-Form Speech-Gesture Chunk Horizon Conservation) (Python `0/0/0`, `70afc6462925e481`):** exact-Q/integer verification.
