# Sweep #6599 — Prediction Intervals with Missing Covariates through Multiple Imputation: Constructive Lean 4 Universal Rubin's-Rules Variance Inflation proving positive between-imputation variance `1 <= vBetw` strictly widens total predictive variance above within-imputation variance `vWith < vWith + vBetw` with exact missing-data inflation `(vWith + vBetw) - vWith = vBetw`. (`arXiv:2612.05868`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Florian D. van Leeuwen, Thom B. Volker, Stef van Buuren ([arXiv:2612.05868](https://arxiv.org/abs/2612.05868))
- **Contribution:** `contributions/2026-12-04_mi-pred-interv-lean` (#6338)
- **Verification:** Python `0/0/0` (`e4bf26413365665e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Rubin's-Rules Variance Inflation proving positive between-imputation variance `1 <= vBetw` strictly widens total predictive variance above within-imputation variance `vWith < vWith + vBetw` with exact missing-data inflation `(vWith + vBetw) - vWith = vBetw`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Rubin Multiple-Imputation Total Predictive-Variance Inflation Identity) (`0/0/0`):** exact arithmetic audit (`e4bf26413365665e`).
