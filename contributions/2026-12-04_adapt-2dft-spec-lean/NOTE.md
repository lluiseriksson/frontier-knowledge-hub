# Adaptive Sampling in Low-Signal 2D Fourier-Transform Spectroscopy: Constructive Lean 4 Universal 2DFT Delay-Grid Reduction proving adaptively acquiring `1 <= meas` (`meas < full`) delay points skips `full - meas` acquisitions with `1 ≤ full - meas`, `full - meas < full`, and `(full - meas) + meas = full`.

- **Original Paper:** Sebastian Stadler, Simon Kehrer, Thorsten Schumacher et al., [arXiv:2611.41418](https://arxiv.org/abs/2611.41418)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b4b6ecbce66c2898`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adapt_2dft_spec.py`](src/verify_adapt_2dft_spec.py), [`lean/Adapt2dftSpec.lean`](lean/Adapt2dftSpec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sebastian Stadler, Simon Kehrer, Thorsten Schumacher et al. ([arXiv:2611.41418](https://arxiv.org/abs/2611.41418), *Adaptive Sampling in Low-Signal 2D Fourier-Transform Spectroscopy*) study Adaptive Sampling in Low-Signal 2D Fourier-Transform Spectroscopy.

## Our Verified Contribution

1. **Universal 2DFT Delay-Grid Reduction proving adaptively acquiring `1 <= meas` (`meas < full`) delay points skips `full - meas` acquisitions with `1 ≤ full - meas`, `full - meas < full`, and `(full - meas) + meas = full`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Signal 2D Fourier-Transform Spectroscopy Adaptive-Sampling Savings Bound) (Python `0/0/0`, `b4b6ecbce66c2898`):** exact-Q/integer verification.
