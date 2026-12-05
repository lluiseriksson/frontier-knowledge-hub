# Sweep #7235 — NASA's Pandora SmallSat Mission: Gaussian Processes for Simulated Stellar Heterogeneity Corrections under Imperfect Stellar Models: Constructive Lean 4 Universal Transit-Bias Reduction proving GP heterogeneity-corrected transmission bias `1 <= bGp` strictly below uncorrected spot/faculae bias `bRaw` (`bGp < bRaw`) eliminates `bRaw - bGp` ppm bias with `1 ≤ bRaw - bGp`, `bRaw - bGp < bRaw`, and `(bRaw - bGp) + bGp = bRaw`. (`arXiv:2611.34720`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Zoe Ko, Peter McGill, Benjamin V. Rackham et al. ([arXiv:2611.34720](https://arxiv.org/abs/2611.34720))
- **Contribution:** `contributions/2026-12-04_pandora-gp-het-lean` (#6973)
- **Verification:** Python `0/0/0` (`3da01ee67ef4e7e7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Transit-Bias Reduction proving GP heterogeneity-corrected transmission bias `1 <= bGp` strictly below uncorrected spot/faculae bias `bRaw` (`bGp < bRaw`) eliminates `bRaw - bGp` ppm bias with `1 ≤ bRaw - bGp`, `bRaw - bGp < bRaw`, and `(bRaw - bGp) + bGp = bRaw`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NASA Pandora Gaussian-Process Stellar-Heterogeneity Transit-Bias Mitigation) (`0/0/0`):** exact arithmetic audit (`3da01ee67ef4e7e7`).
