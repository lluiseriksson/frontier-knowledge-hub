# Sweep #5711 — Scaling Laws for End-to-End LeVJEPA Pretraining: Compute- and Data-Efficient Representation Learning: Constructive Lean 4 Universal JEPA Masking Compute Reduction proving encoding only `vVis < nTot` unmasked patches across `B >= 1` batch frames strictly reduces encoder tokens `B * vVis < B * nTot` by exact masked tokens `B * (nTot - vVis)` (`arXiv:2612.06223`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Andy Zeyi Liu, Hoaran Sun, Yagiz Devre, Lukas Kuhn, Michael Li, Lucas Maes, Lucas Baker, Randall Balestriero, John Sous ([arXiv:2612.06223](https://arxiv.org/abs/2612.06223))
- **Contribution:** `contributions/2026-12-04_levjepa-scale-lean` (#5535)
- **Verification:** Python `0/0/0` (`d10a79f09198fdcb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal JEPA Masking Compute Reduction proving encoding only `vVis < nTot` unmasked patches across `B >= 1` batch frames strictly reduces encoder tokens `B * vVis < B * nTot` by exact masked tokens `B * (nTot - vVis)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LeVJEPA Masked-Patch Pretraining Visible-Token Encoder Compute Savings) (`0/0/0`):** exact arithmetic audit (`d10a79f09198fdcb`).
