# Sweep #6175 — CFD-Derived versus Uniform Static Pressure Loading in Biomechanical Modelling of Abdominal Aortic Aneurysms: Constructive Lean 4 Universal Peak Wall-Stress Bracket proving uniform-pressure stress `sUnif` bounded by regional CFD extremes `sMin <= sUnif <= sMax` splits the stress envelope exactly as `(sUnif - sMin) + (sMax - sUnif) = sMax - sMin`. (`arXiv:2612.05498`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Mohammad Najafidoust, Benjamin Fritz Zwick, Mostafa Jamshidian, Adam Wittek, Karol Miller ([arXiv:2612.05498](https://arxiv.org/abs/2612.05498))
- **Contribution:** `contributions/2026-12-04_aaa-biom-pdiff-lean` (#5962)
- **Verification:** Python `0/0/0` (`728b7d32af1f1fc7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Peak Wall-Stress Bracket proving uniform-pressure stress `sUnif` bounded by regional CFD extremes `sMin <= sUnif <= sMax` splits the stress envelope exactly as `(sUnif - sMin) + (sMax - sUnif) = sMax - sMin`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Biomechanical AAA Peak Wall-Stress Envelope Decomposition) (`0/0/0`):** exact arithmetic audit (`728b7d32af1f1fc7`).
