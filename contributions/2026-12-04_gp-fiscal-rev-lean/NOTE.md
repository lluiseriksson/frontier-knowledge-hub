# Gaussian process forecasting of fiscal revenue: probabilistic forecasts from short annual series: Constructive Lean 4 Universal GP Posterior Variance Reduction proving positive conditioning information gain `1 <= vGain` with `vPost + vGain = vPrior` strictly contracts forecast variance `vPost < vPrior` with exact reduction `vPrior - vPost = vGain`

- **Original Paper:** Jia Cai, [arXiv:2612.04903](https://arxiv.org/abs/2612.04903)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2173e8edc329ba7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gp_fiscal_rev.py`](src/verify_gp_fiscal_rev.py), [`lean/GpFiscalRev.lean`](lean/GpFiscalRev.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jia Cai ([arXiv:2612.04903](https://arxiv.org/abs/2612.04903), *Gaussian process forecasting of fiscal revenue: probabilistic forecasts from short annual series*) study Gaussian process forecasting of fiscal revenue: probabilistic forecasts from short annual series.

## Our Verified Contribution

1. **Universal GP Posterior Variance Reduction proving positive conditioning information gain `1 <= vGain` with `vPost + vGain = vPrior` strictly contracts forecast variance `vPost < vPrior` with exact reduction `vPrior - vPost = vGain` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaussian Process Fiscal-Revenue Posterior Variance Contraction) (Python `0/0/0`, `e2173e8edc329ba7`):** exact-Q/integer verification.
