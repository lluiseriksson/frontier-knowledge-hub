# Uncertainty-Aware Classifier Accuracy Prediction under Prior Probability Shift: Constructive Lean 4 Universal target-prior simplex law proving shifted positive and negative class prevalences (`pPos + pNeg = pTot`) bound positive prevalence (`pPos <= pTot`) and uniquely determine complement prevalence (`pNeg = pTot - pPos`)

- **Original Paper:** Lorenzo Volpi, Alejandro Moreo, Fabrizio Sebastiani, [arXiv:2612.01885](https://arxiv.org/abs/2612.01885)
- **Date (UTC):** 2026-12-04T09:44:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b3f5d7fe0d0c8159`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_prior_shift_acc.py`](src/verify_prior_shift_acc.py), [`lean/PriorShiftAcc.lean`](lean/PriorShiftAcc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lorenzo Volpi, Alejandro Moreo, Fabrizio Sebastiani ([arXiv:2612.01885](https://arxiv.org/abs/2612.01885), *Uncertainty-Aware Classifier Accuracy Prediction under Prior Probability Shift*) study Uncertainty-Aware Classifier Accuracy Prediction under Prior Probability Shift.

## Our Verified Contribution

1. **Universal target-prior simplex law proving shifted positive and negative class prevalences (`pPos + pNeg = pTot`) bound positive prevalence (`pPos <= pTot`) and uniquely determine complement prevalence (`pNeg = pTot - pPos`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Prior-Probability-Shift Binary Class-Prevalence Simplex Conservation) (Python `0/0/0`, `b3f5d7fe0d0c8159`):** exact-Q/integer verification.
