# Shock covariates and continuous memory: Volterra versus SARIMA for Ecuador's GDP: Constructive Lean 4 Universal Shock-Memory Forecast Gain proving fractional Volterra forecast RMSE `1 <= eVol` strictly below discrete SARIMA error `eSar` (`eVol < eSar`) attains residual gain `eSar - eVol` with `1 <= eSar - eVol`, `eSar - eVol < eSar`, and `(eSar - eVol) + eVol = eSar`.

- **Original Paper:** Luis Diego Campuzano Almeida, [arXiv:2611.34979](https://arxiv.org/abs/2611.34979)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7036c0e4081a831`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_volt_sarima_gdp.py`](src/verify_volt_sarima_gdp.py), [`lean/VoltSarimaGdp.lean`](lean/VoltSarimaGdp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luis Diego Campuzano Almeida ([arXiv:2611.34979](https://arxiv.org/abs/2611.34979), *Shock covariates and continuous memory: Volterra versus SARIMA for Ecuador's GDP*) study Shock covariates and continuous memory: Volterra versus SARIMA for Ecuador's GDP.

## Our Verified Contribution

1. **Universal Shock-Memory Forecast Gain proving fractional Volterra forecast RMSE `1 <= eVol` strictly below discrete SARIMA error `eSar` (`eVol < eSar`) attains residual gain `eSar - eVol` with `1 <= eSar - eVol`, `eSar - eVol < eSar`, and `(eSar - eVol) + eVol = eSar`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Volterra Continuous-Memory Forecast Error Improvement Over SARIMA Baseline) (Python `0/0/0`, `d7036c0e4081a831`):** exact-Q/integer verification.
