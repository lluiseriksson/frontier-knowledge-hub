# Sweep #7435 — Measuring the Roughness of Quasi-Circular Interfaces at Finite Resolution: Constructive Lean 4 Universal Resolution-Bias Variance Split proving measured quasi-circular roughness variance `wObs` decomposed into intrinsic interface roughness `wTrue` plus finite-pixel resolution bias `1 <= wPix` (`wTrue + wPix = wObs`) satisfies `wTrue < wObs` and `wObs - wTrue = wPix`. (`arXiv:2611.34556`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Ralph Bulanadi, Asraful Haque, Sumner B. Harris et al. ([arXiv:2611.34556](https://arxiv.org/abs/2611.34556))
- **Contribution:** `contributions/2026-12-04_qcirc-rough-res-lean` (#7173)
- **Verification:** Python `0/0/0` (`0de429756a052ab6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Resolution-Bias Variance Split proving measured quasi-circular roughness variance `wObs` decomposed into intrinsic interface roughness `wTrue` plus finite-pixel resolution bias `1 <= wPix` (`wTrue + wPix = wObs`) satisfies `wTrue < wObs` and `wObs - wTrue = wPix`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Finite-Resolution Quasi-Circular Interface True-Roughness vs Pixelation-Bias Split) (`0/0/0`):** exact arithmetic audit (`0de429756a052ab6`).
