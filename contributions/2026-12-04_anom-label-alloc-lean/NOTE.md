# Few Anomaly Labels Are Better Spent on Training Than on Detector Selection: Constructive Lean 4 Universal label-budget conservation proving shifting `d <= nSel` scarce anomaly labels from detector selection into model training preserves total annotation budget (`(nTrain + d) + (nSel - d) = nTrain + nSel`)

- **Original Paper:** Alexander Apartsin, Yehudit Aperstein, [arXiv:2612.01629](https://arxiv.org/abs/2612.01629)
- **Date (UTC):** 2026-12-04T09:45:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c69b4d33342e1763`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anom_label_alloc.py`](src/verify_anom_label_alloc.py), [`lean/AnomLabelAlloc.lean`](lean/AnomLabelAlloc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Apartsin, Yehudit Aperstein ([arXiv:2612.01629](https://arxiv.org/abs/2612.01629), *Few Anomaly Labels Are Better Spent on Training Than on Detector Selection*) study Few Anomaly Labels Are Better Spent on Training Than on Detector Selection.

## Our Verified Contribution

1. **Universal label-budget conservation proving shifting `d <= nSel` scarce anomaly labels from detector selection into model training preserves total annotation budget (`(nTrain + d) + (nSel - d) = nTrain + nSel`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Anomaly-Label Budget Reallocation Conservation) (Python `0/0/0`, `c69b4d33342e1763`):** exact-Q/integer verification.
