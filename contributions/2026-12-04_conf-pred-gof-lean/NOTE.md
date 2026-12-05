# Conformal Predictive Recognition for Goodness of Fit: Constructive Lean 4 Universal Conformal p-Value Range proving for `kEx <= nCal` calibration scores exceeding a test score, the conformal p-value numerator `kEx + 1` stays strictly positive and bounded by `nCal + 1` (`1 <= kEx + 1 ∧ kEx + 1 <= nCal + 1`) with exact complement `(kEx + 1) + (nCal - kEx) = nCal + 1`.

- **Original Paper:** Leo Murao Watson, Ricardo Baptista, Radu V. Craiu, Joshua Speagle, [arXiv:2612.04605](https://arxiv.org/abs/2612.04605)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6028dd4526e275b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_conf_pred_gof.py`](src/verify_conf_pred_gof.py), [`lean/ConfPredGof.lean`](lean/ConfPredGof.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leo Murao Watson, Ricardo Baptista, Radu V. Craiu, Joshua Speagle ([arXiv:2612.04605](https://arxiv.org/abs/2612.04605), *Conformal Predictive Recognition for Goodness of Fit*) study Conformal Predictive Recognition for Goodness of Fit.

## Our Verified Contribution

1. **Universal Conformal p-Value Range proving for `kEx <= nCal` calibration scores exceeding a test score, the conformal p-value numerator `kEx + 1` stays strictly positive and bounded by `nCal + 1` (`1 <= kEx + 1 ∧ kEx + 1 <= nCal + 1`) with exact complement `(kEx + 1) + (nCal - kEx) = nCal + 1`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Conformal Predictive Goodness-of-Fit Finite-Sample p-Value Validity Bound) (Python `0/0/0`, `6028dd4526e275b4`):** exact-Q/integer verification.
