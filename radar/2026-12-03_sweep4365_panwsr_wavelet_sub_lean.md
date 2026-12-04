# Sweep #4365 — PanWSR: Frequency Conditioned Wavelet Scale Recurrent Fusion for Pansharpening: Constructive Lean 4 Universal 2D-DWT coefficient conservation proving splitting a `(2 * H) x (2 * W)` image into LL, LH, HL, and HH quarter-size wavelet subbands preserves exact sample count (`4 * (H * W) = (2 * H) * (2 * W)`) (`arXiv:2612.00786`)

- **Date (UTC):** 2026-12-04T12:05:43Z
- **Original author(s):** Jiancheng Wang, Wei Wang, Lipu Peng, Yannan Chen, Sicheng Zhang, Cong Wang ([arXiv:2612.00786](https://arxiv.org/abs/2612.00786))
- **Contribution:** `contributions/2026-12-04_panwsr-wavelet-sub-lean` (#4262)
- **Verification:** Python `0/0/0` (`af3f8aad2625f7e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 2D-DWT coefficient conservation proving splitting a `(2 * H) x (2 * W)` image into LL, LH, HL, and HH quarter-size wavelet subbands preserves exact sample count (`4 * (H * W) = (2 * H) * (2 * W)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PanWSR 2D-Wavelet Four-Subband Coefficient Conservation) (`0/0/0`):** exact arithmetic audit (`af3f8aad2625f7e8`).
