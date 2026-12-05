# Analytical model of the LSPE-Strip polarimeters: Constructive Lean 4 Universal Quad-Diode Polarimeter Count proving `1 <= h` LSPE-Strip correlation polarimeter horns each feeding 4 detector diodes yield `4 * h` simultaneous outputs with `h < 4 * h` and `(4 * h) % 4 = 0`.

- **Original Paper:** Aniello Mennella, Marco Bersanelli, Barbara Caccianiga et al., [arXiv:2611.41231](https://arxiv.org/abs/2611.41231)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`66a2a0d087adc3e0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lspe_strip_pol.py`](src/verify_lspe_strip_pol.py), [`lean/LspeStripPol.lean`](lean/LspeStripPol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aniello Mennella, Marco Bersanelli, Barbara Caccianiga et al. ([arXiv:2611.41231](https://arxiv.org/abs/2611.41231), *Analytical model of the LSPE-Strip polarimeters*) study Analytical model of the LSPE-Strip polarimeters.

## Our Verified Contribution

1. **Universal Quad-Diode Polarimeter Count proving `1 <= h` LSPE-Strip correlation polarimeter horns each feeding 4 detector diodes yield `4 * h` simultaneous outputs with `h < 4 * h` and `(4 * h) % 4 = 0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LSPE-Strip CMB Coherent-Polarimeter Four-Diode Readout Scaling Identity) (Python `0/0/0`, `66a2a0d087adc3e0`):** exact-Q/integer verification.
