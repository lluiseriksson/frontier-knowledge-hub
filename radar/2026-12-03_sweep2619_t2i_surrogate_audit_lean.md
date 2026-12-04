# Sweep #2619 — Bias Before Pixels: A Surrogate Framework for Auditing Demographic Bias in Text-to-Image Models: Constructive Lean 4 Universal auditing-compute reduction proving prompt-level surrogate evaluation (`p * cSurr`) beats `b`-image diffusion generation (`p * (b * cDiff)`) by exact `p * (b*cDiff - cSurr)` whenever `cSurr < b * cDiff` (`arXiv:2612.03974`)

- **Date (UTC):** 2026-12-04T02:34:20Z
- **Original author(s):** Rayyan Ahmed, Enzo Tartaglione, Stephan Alaniz ([arXiv:2612.03974](https://arxiv.org/abs/2612.03974))
- **Contribution:** `contributions/2026-12-03_t2i-surrogate-audit-lean` (#2544)
- **Verification:** Python `0/0/0` (`876caa3b61939b62`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal auditing-compute reduction proving prompt-level surrogate evaluation (`p * cSurr`) beats `b`-image diffusion generation (`p * (b * cDiff)`) by exact `p * (b*cDiff - cSurr)` whenever `cSurr < b * cDiff` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Bias-Before-Pixels Surrogate Demographic Auditing Compute Dominance) (`0/0/0`):** exact arithmetic audit (`876caa3b61939b62`).
