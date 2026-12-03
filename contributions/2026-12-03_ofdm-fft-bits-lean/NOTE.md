# New Number Formats for DSP: A Case Study on FFT IP Cores in Optical OFDM Transceivers: Constructive Lean 4 Universal FFT-core bit-width compression theorem (`N > 0`, `blo < bhi`)

- **Original Paper:** Lukas Krupp, Gustavo Magalhães Gomes De Souza, Sani Nassif, Norbert Wehn, [arXiv:2612.02616](https://arxiv.org/abs/2612.02616)
- **Date (UTC):** 2026-12-03T22:41:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`228b0b7c6637900d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ofdm_fft_bits.py`](src/verify_ofdm_fft_bits.py), [`lean/OfdmFftBits.lean`](lean/OfdmFftBits.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lukas Krupp, Gustavo Magalhães Gomes De Souza, Sani Nassif, Norbert Wehn ([arXiv:2612.02616](https://arxiv.org/abs/2612.02616), *New Number Formats for DSP: A Case Study on FFT IP Cores in Optical OFDM Transceivers*) study New Number Formats for DSP: A Case Study on FFT IP Cores in Optical OFDM Transceivers.

## Our Verified Contribution

1. **Universal FFT-core bit-width compression theorem (`N > 0`, `blo < bhi`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Optical OFDM FFT Number Formats: Reduced-Precision Memory Footprint Law) (Python `0/0/0`, `228b0b7c6637900d`):** exact-Q/integer verification.
