# Prediction Intervals with Missing Covariates through Multiple Imputation: Constructive Lean 4 Universal Rubin's-Rules Variance Inflation proving positive between-imputation variance `1 <= vBetw` strictly widens total predictive variance above within-imputation variance `vWith < vWith + vBetw` with exact missing-data inflation `(vWith + vBetw) - vWith = vBetw`.

- **Original Paper:** Florian D. van Leeuwen, Thom B. Volker, Stef van Buuren, [arXiv:2612.05868](https://arxiv.org/abs/2612.05868)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e4bf26413365665e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mi_pred_interv.py`](src/verify_mi_pred_interv.py), [`lean/MiPredInterv.lean`](lean/MiPredInterv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Florian D. van Leeuwen, Thom B. Volker, Stef van Buuren ([arXiv:2612.05868](https://arxiv.org/abs/2612.05868), *Prediction Intervals with Missing Covariates through Multiple Imputation*) study Prediction Intervals with Missing Covariates through Multiple Imputation.

## Our Verified Contribution

1. **Universal Rubin's-Rules Variance Inflation proving positive between-imputation variance `1 <= vBetw` strictly widens total predictive variance above within-imputation variance `vWith < vWith + vBetw` with exact missing-data inflation `(vWith + vBetw) - vWith = vBetw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rubin Multiple-Imputation Total Predictive-Variance Inflation Identity) (Python `0/0/0`, `e4bf26413365665e`):** exact-Q/integer verification.
