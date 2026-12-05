# Sweep #6655 — Performance of the first FBK DC-RSD1 production: Constructive Lean 4 Universal Resistive-Pad Charge Partition proving a total collected charge `qTot` split between primary pad `qMain` and neighboring pads `1 <= qNbr` (`qMain + qNbr = qTot`) satisfies `qMain < qTot` and `qTot - qMain = qNbr`. (`arXiv:2611.41805`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** A. Cassese, R. Arcidiacono, G. Bardelli et al. ([arXiv:2611.41805](https://arxiv.org/abs/2611.41805))
- **Contribution:** `contributions/2026-12-04_fbk-dc-rsd1-lean` (#6394)
- **Verification:** Python `0/0/0` (`ec9f6c7aca3c3a5d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Resistive-Pad Charge Partition proving a total collected charge `qTot` split between primary pad `qMain` and neighboring pads `1 <= qNbr` (`qMain + qNbr = qTot`) satisfies `qMain < qTot` and `qTot - qMain = qNbr`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (FBK DC-RSD1 Resistive-Silicon-Detector Charge-Sharing Conservation) (`0/0/0`):** exact arithmetic audit (`ec9f6c7aca3c3a5d`).
