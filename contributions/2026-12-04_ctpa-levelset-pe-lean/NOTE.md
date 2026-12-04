# Level-Set-Guided CNN-Based Segmentation of CTPA Scans for Pulmonary Emboli Extraction: Constructive Lean 4 Universal level-set interface separation proving interior embolus values (`phiIn < 0`) and exterior lumen values (`0 < phiOut`) on `Int` satisfy strict cross-contour gap `2 <= phiOut - phiIn` and `phiOut - phiIn = phiOut + (-phiIn)`

- **Original Paper:** Dimitra-Christina Koutsiou, Michalis Savelonas, Foteini Malli, Dimitris Iakovidis, [arXiv:2612.02171](https://arxiv.org/abs/2612.02171)
- **Date (UTC):** 2026-12-04T09:44:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a995560054e9b11d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ctpa_levelset_pe.py`](src/verify_ctpa_levelset_pe.py), [`lean/CtpaLevelsetPe.lean`](lean/CtpaLevelsetPe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dimitra-Christina Koutsiou, Michalis Savelonas, Foteini Malli, Dimitris Iakovidis ([arXiv:2612.02171](https://arxiv.org/abs/2612.02171), *Level-Set-Guided CNN-Based Segmentation of CTPA Scans for Pulmonary Emboli Extraction*) study Level-Set-Guided CNN-Based Segmentation of CTPA Scans for Pulmonary Emboli Extraction.

## Our Verified Contribution

1. **Universal level-set interface separation proving interior embolus values (`phiIn < 0`) and exterior lumen values (`0 < phiOut`) on `Int` satisfy strict cross-contour gap `2 <= phiOut - phiIn` and `phiOut - phiIn = phiOut + (-phiIn)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CTPA Level-Set Pulmonary-Emboli Zero-Contour Sign-Separation Law) (Python `0/0/0`, `a995560054e9b11d`):** exact-Q/integer verification.
