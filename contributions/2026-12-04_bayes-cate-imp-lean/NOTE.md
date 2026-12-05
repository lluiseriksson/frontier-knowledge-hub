# Bayesian Imputation for Conditional Average Treatment Effect Estimation with Missing Binary Treatments: Constructive Lean 4 Universal Imputed-Cohort Conservation proving incorporating `1 <= nMis` imputed missing-treatment units alongside `1 <= nObs` observed units strictly expands effective causal sample `nObs < nObs + nMis` with exact recovery `(nObs + nMis) - nObs = nMis`.

- **Original Paper:** Joshua Lim, Jerome P. Reiter, [arXiv:2612.04553](https://arxiv.org/abs/2612.04553)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a936f920892ce998`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bayes_cate_imp.py`](src/verify_bayes_cate_imp.py), [`lean/BayesCateImp.lean`](lean/BayesCateImp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joshua Lim, Jerome P. Reiter ([arXiv:2612.04553](https://arxiv.org/abs/2612.04553), *Bayesian Imputation for Conditional Average Treatment Effect Estimation with Missing Binary Treatments*) study Bayesian Imputation for Conditional Average Treatment Effect Estimation with Missing Binary Treatments.

## Our Verified Contribution

1. **Universal Imputed-Cohort Conservation proving incorporating `1 <= nMis` imputed missing-treatment units alongside `1 <= nObs` observed units strictly expands effective causal sample `nObs < nObs + nMis` with exact recovery `(nObs + nMis) - nObs = nMis`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bayesian CATE Imputation Observed-vs-Missing Treatment Sample Partition) (Python `0/0/0`, `a936f920892ce998`):** exact-Q/integer verification.
