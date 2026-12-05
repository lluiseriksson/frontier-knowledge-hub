# Sweep #6687 — Adaptive Sampling in Low-Signal 2D Fourier-Transform Spectroscopy: Constructive Lean 4 Universal 2DFT Delay-Grid Reduction proving adaptively acquiring `1 <= meas` (`meas < full`) delay points skips `full - meas` acquisitions with `1 ≤ full - meas`, `full - meas < full`, and `(full - meas) + meas = full`. (`arXiv:2611.41418`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Sebastian Stadler, Simon Kehrer, Thorsten Schumacher et al. ([arXiv:2611.41418](https://arxiv.org/abs/2611.41418))
- **Contribution:** `contributions/2026-12-04_adapt-2dft-spec-lean` (#6426)
- **Verification:** Python `0/0/0` (`b4b6ecbce66c2898`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 2DFT Delay-Grid Reduction proving adaptively acquiring `1 <= meas` (`meas < full`) delay points skips `full - meas` acquisitions with `1 ≤ full - meas`, `full - meas < full`, and `(full - meas) + meas = full`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Low-Signal 2D Fourier-Transform Spectroscopy Adaptive-Sampling Savings Bound) (`0/0/0`):** exact arithmetic audit (`b4b6ecbce66c2898`).
