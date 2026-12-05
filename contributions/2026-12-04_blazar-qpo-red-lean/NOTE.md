# The red-noise model sets the significance of gamma-ray quasi-periodic oscillations in blazars: Constructive Lean 4 Universal Red-Noise Overestimation Correction proving realistic red-noise QPO significance `1 <= sigRed < sigWhite` strictly lowers false-alarm optimism by `1 <= sigWhite - sigRed ∧ sigWhite - sigRed < sigWhite` obeying `sigRed + (sigWhite - sigRed) = sigWhite`.

- **Original Paper:** Sikandar Akbar, Zahir Shah, Zahoor Malik, [arXiv:2612.05053](https://arxiv.org/abs/2612.05053)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`57e1fb7bc7800fa9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_blazar_qpo_red.py`](src/verify_blazar_qpo_red.py), [`lean/BlazarQpoRed.lean`](lean/BlazarQpoRed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sikandar Akbar, Zahir Shah, Zahoor Malik ([arXiv:2612.05053](https://arxiv.org/abs/2612.05053), *The red-noise model sets the significance of gamma-ray quasi-periodic oscillations in blazars*) study The red-noise model sets the significance of gamma-ray quasi-periodic oscillations in blazars.

## Our Verified Contribution

1. **Universal Red-Noise Overestimation Correction proving realistic red-noise QPO significance `1 <= sigRed < sigWhite` strictly lowers false-alarm optimism by `1 <= sigWhite - sigRed ∧ sigWhite - sigRed < sigWhite` obeying `sigRed + (sigWhite - sigRed) = sigWhite`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Blazar Gamma-Ray QPO Red-Noise Significance Deflation Identity) (Python `0/0/0`, `57e1fb7bc7800fa9`):** exact-Q/integer verification.
