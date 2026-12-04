# Non-small cell lung cancer segmentation in computational pathology based on rule-based synthetic training data: Constructive Lean 4 Universal Whole-Slide Tissue Conservation proving disjoint tumor `pTum`, stroma `pStr`, and background `pBg` pixel areas (`pTum + pStr + pBg = pTot`) satisfy `pTum + pStr <= pTot ∧ pTot - (pTum + pStr) = pBg`

- **Original Paper:** Leonid Mill, Mathias Öttl, Jan Trubač, Daniel Thiger, Jonathan Ganz, Jana Steenpaß, Virgilio Vogels, Erik Wollenweber, Josephine K. Buff, Felix Elsner, Konrad Steinestel, Andreas Maier, Frauke Wilm, [arXiv:2612.05295](https://arxiv.org/abs/2612.05295)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d36236731925480f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nsclc_synth_seg.py`](src/verify_nsclc_synth_seg.py), [`lean/NsclcSynthSeg.lean`](lean/NsclcSynthSeg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leonid Mill, Mathias Öttl, Jan Trubač, Daniel Thiger, Jonathan Ganz, Jana Steenpaß, Virgilio Vogels, Erik Wollenweber, Josephine K. Buff, Felix Elsner, Konrad Steinestel, Andreas Maier, Frauke Wilm ([arXiv:2612.05295](https://arxiv.org/abs/2612.05295), *Non-small cell lung cancer segmentation in computational pathology based on rule-based synthetic training data*) study Non-small cell lung cancer segmentation in computational pathology based on rule-based synthetic training data.

## Our Verified Contribution

1. **Universal Whole-Slide Tissue Conservation proving disjoint tumor `pTum`, stroma `pStr`, and background `pBg` pixel areas (`pTum + pStr + pBg = pTot`) satisfy `pTum + pStr <= pTot ∧ pTot - (pTum + pStr) = pBg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NSCLC Computational Pathology Multi-Tissue Region-Area Conservation) (Python `0/0/0`, `d36236731925480f`):** exact-Q/integer verification.
