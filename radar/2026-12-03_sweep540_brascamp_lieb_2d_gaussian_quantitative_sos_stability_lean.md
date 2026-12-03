# Sweep #540 — Quantitative Stability for Brascamp-Lieb Inequalities: Constructive Lean 4 Exact 2D Gaussian Determinant-Concavity SOS Stability Identity & Proportional-Covariance Rigidity (`arXiv:2612.02326`)

- **Date (UTC):** 2026-12-03T01:47:28Z
- **Original author(s):** Bader Ammari & Alessio Figalli ([arXiv:2612.02326](https://arxiv.org/abs/2612.02326))
- **Contribution:** `contributions/2026-12-03_brascamp-lieb-2d-gaussian-quantitative-sos-stability-lean` (#524)
- **Verification:** Python `0/0/0` (`92599c5f2438f81c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact 2D Gaussian Quantitative SOS Stability & Rigidity (Lean 4 `2/2`, `0 Classical.choice`):** proves `(ax)^2(T^2 - 4 dA dB) = u^4 + 2 u^2(x^2 dA + a^2 dB) + (x^2 dA - a^2 dB)^2 >= 0` with exact proportional-covariance rigidity.
  - **4,096-Pair Positive-Definite Covariance Audit (`0/0/0`):** verifies exact SOS stability & `70` proportional-optimizer equality hits.
