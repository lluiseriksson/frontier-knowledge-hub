# A transductive framework for boosting zero-shot out-of-distribution detection: Constructive Lean 4 Universal OOD/ID decision-boundary separation proving `sOOD < thr < sID` guarantees at least unit margin on both sides (`2 <= sID - sOOD`) and exact separation additivity `(thr - sOOD) + (sID - thr) = sID - sOOD`

- **Original Paper:** Matheus V. Todescato, Galadrielle Humblot-Renaux, Thomas B. Moeslund, Joel L. Carbonera, [arXiv:2612.02323](https://arxiv.org/abs/2612.02323)
- **Date (UTC):** 2026-12-04T09:44:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`67bb2724f66260fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_transduct_zs_ood.py`](src/verify_transduct_zs_ood.py), [`lean/TransductZsOod.lean`](lean/TransductZsOod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matheus V. Todescato, Galadrielle Humblot-Renaux, Thomas B. Moeslund, Joel L. Carbonera ([arXiv:2612.02323](https://arxiv.org/abs/2612.02323), *A transductive framework for boosting zero-shot out-of-distribution detection*) study A transductive framework for boosting zero-shot out-of-distribution detection.

## Our Verified Contribution

1. **Universal OOD/ID decision-boundary separation proving `sOOD < thr < sID` guarantees at least unit margin on both sides (`2 <= sID - sOOD`) and exact separation additivity `(thr - sOOD) + (sID - thr) = sID - sOOD` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Transductive Zero-Shot OOD-Detection Threshold-Separation Margin Law) (Python `0/0/0`, `67bb2724f66260fe`):** exact-Q/integer verification.
