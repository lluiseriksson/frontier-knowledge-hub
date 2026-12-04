# SigMI: Sigmoid Contrastive Models Estimate Pointwise Mutual Information: Constructive Lean 4 Universal Contrastive Logit-Difference Antisymmetry proving positive-vs-negative log-odds margin `(sPos - sNeg) + (sNeg - sPos) = 0`

- **Original Paper:** Nicolas Stellwag, Caterina Galatà, Romain Valabregue, William M. Wells III, Nazim Haouchine, Reuben Dorent, [arXiv:2612.00292](https://arxiv.org/abs/2612.00292)
- **Date (UTC):** 2026-12-04T12:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8758023446af0e15`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sigmi_pmi_est.py`](src/verify_sigmi_pmi_est.py), [`lean/SigmiPmiEst.lean`](lean/SigmiPmiEst.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicolas Stellwag, Caterina Galatà, Romain Valabregue, William M. Wells III, Nazim Haouchine, Reuben Dorent ([arXiv:2612.00292](https://arxiv.org/abs/2612.00292), *SigMI: Sigmoid Contrastive Models Estimate Pointwise Mutual Information*) study SigMI: Sigmoid Contrastive Models Estimate Pointwise Mutual Information.

## Our Verified Contribution

1. **Universal Contrastive Logit-Difference Antisymmetry proving positive-vs-negative log-odds margin `(sPos - sNeg) + (sNeg - sPos) = 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SigMI Contrastive Logit-PMI Antisymmetry Identity) (Python `0/0/0`, `8758023446af0e15`):** exact-Q/integer verification.
