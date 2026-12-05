# Sweep #6571 — Bayesian Imputation for Conditional Average Treatment Effect Estimation with Missing Binary Treatments: Constructive Lean 4 Universal Imputed-Cohort Conservation proving incorporating `1 <= nMis` imputed missing-treatment units alongside `1 <= nObs` observed units strictly expands effective causal sample `nObs < nObs + nMis` with exact recovery `(nObs + nMis) - nObs = nMis`. (`arXiv:2612.04553`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Joshua Lim, Jerome P. Reiter ([arXiv:2612.04553](https://arxiv.org/abs/2612.04553))
- **Contribution:** `contributions/2026-12-04_bayes-cate-imp-lean` (#6310)
- **Verification:** Python `0/0/0` (`a936f920892ce998`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Imputed-Cohort Conservation proving incorporating `1 <= nMis` imputed missing-treatment units alongside `1 <= nObs` observed units strictly expands effective causal sample `nObs < nObs + nMis` with exact recovery `(nObs + nMis) - nObs = nMis`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Bayesian CATE Imputation Observed-vs-Missing Treatment Sample Partition) (`0/0/0`):** exact arithmetic audit (`a936f920892ce998`).
