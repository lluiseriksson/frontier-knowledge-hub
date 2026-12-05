# Sweep #6148 — Origins of noise robustness in binary-amplitude wavefront shaping: Constructive Lean 4 Universal Binary-Mask Survival Bound proving that when `err < act <= nModes` DMD pixels flip under measurement noise, strictly positive uncorrupted active modes `act - err >= 1` remain with exact conservation `(act - err) + err + (nModes - act) = nModes`. (`arXiv:2612.04741`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Hakan Alıcı, Hasan Yılmaz ([arXiv:2612.04741](https://arxiv.org/abs/2612.04741))
- **Contribution:** `contributions/2026-12-04_binamp-wfs-snr-lean` (#5935)
- **Verification:** Python `0/0/0` (`be60ba8ffda942fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Binary-Mask Survival Bound proving that when `err < act <= nModes` DMD pixels flip under measurement noise, strictly positive uncorrupted active modes `act - err >= 1` remain with exact conservation `(act - err) + err + (nModes - act) = nModes`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Binary-Amplitude Wavefront Shaping Noise Robustness Budget) (`0/0/0`):** exact arithmetic audit (`be60ba8ffda942fe`).
