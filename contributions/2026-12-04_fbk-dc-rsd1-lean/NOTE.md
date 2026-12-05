# Performance of the first FBK DC-RSD1 production: Constructive Lean 4 Universal Resistive-Pad Charge Partition proving a total collected charge `qTot` split between primary pad `qMain` and neighboring pads `1 <= qNbr` (`qMain + qNbr = qTot`) satisfies `qMain < qTot` and `qTot - qMain = qNbr`.

- **Original Paper:** A. Cassese, R. Arcidiacono, G. Bardelli et al., [arXiv:2611.41805](https://arxiv.org/abs/2611.41805)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec9f6c7aca3c3a5d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fbk_dc_rsd1.py`](src/verify_fbk_dc_rsd1.py), [`lean/FbkDcRsd1.lean`](lean/FbkDcRsd1.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Cassese, R. Arcidiacono, G. Bardelli et al. ([arXiv:2611.41805](https://arxiv.org/abs/2611.41805), *Performance of the first FBK DC-RSD1 production*) study Performance of the first FBK DC-RSD1 production.

## Our Verified Contribution

1. **Universal Resistive-Pad Charge Partition proving a total collected charge `qTot` split between primary pad `qMain` and neighboring pads `1 <= qNbr` (`qMain + qNbr = qTot`) satisfies `qMain < qTot` and `qTot - qMain = qNbr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FBK DC-RSD1 Resistive-Silicon-Detector Charge-Sharing Conservation) (Python `0/0/0`, `ec9f6c7aca3c3a5d`):** exact-Q/integer verification.
