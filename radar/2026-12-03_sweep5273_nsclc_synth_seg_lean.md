# Sweep #5273 — Non-small cell lung cancer segmentation in computational pathology based on rule-based synthetic training data: Constructive Lean 4 Universal Whole-Slide Tissue Conservation proving disjoint tumor `pTum`, stroma `pStr`, and background `pBg` pixel areas (`pTum + pStr + pBg = pTot`) satisfy `pTum + pStr <= pTot ∧ pTot - (pTum + pStr) = pBg` (`arXiv:2612.05295`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Leonid Mill, Mathias Öttl, Jan Trubač, Daniel Thiger, Jonathan Ganz, Jana Steenpaß, Virgilio Vogels, Erik Wollenweber, Josephine K. Buff, Felix Elsner, Konrad Steinestel, Andreas Maier, Frauke Wilm ([arXiv:2612.05295](https://arxiv.org/abs/2612.05295))
- **Contribution:** `contributions/2026-12-04_nsclc-synth-seg-lean` (#5109)
- **Verification:** Python `0/0/0` (`d36236731925480f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Whole-Slide Tissue Conservation proving disjoint tumor `pTum`, stroma `pStr`, and background `pBg` pixel areas (`pTum + pStr + pBg = pTot`) satisfy `pTum + pStr <= pTot ∧ pTot - (pTum + pStr) = pBg` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NSCLC Computational Pathology Multi-Tissue Region-Area Conservation) (`0/0/0`):** exact arithmetic audit (`d36236731925480f`).
