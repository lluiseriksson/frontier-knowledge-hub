# Mean-Reverting Neural Controlled Stochastic Differential Equations for Financial Volatility Forecasting: Constructive Lean 4 Universal Mean-Reversion Convex Sandwich proving that for mean-reversion rate `alpha <= den` and volatility above long-run mean `theta <= v`, one discrete Euler mean-reverting step `(den - alpha) * v + alpha * theta` stays monotonically trapped inside `[den * theta, den * v]`

- **Original Paper:** Sayan Dhana, Aryan Bhambub, Selvaraju Natarajana, [arXiv:2612.05357](https://arxiv.org/abs/2612.05357)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`de107cf9c99ff269`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_meanrev_ncde_vol.py`](src/verify_meanrev_ncde_vol.py), [`lean/MeanrevNcdeVol.lean`](lean/MeanrevNcdeVol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sayan Dhana, Aryan Bhambub, Selvaraju Natarajana ([arXiv:2612.05357](https://arxiv.org/abs/2612.05357), *Mean-Reverting Neural Controlled Stochastic Differential Equations for Financial Volatility Forecasting*) study Mean-Reverting Neural Controlled Stochastic Differential Equations for Financial Volatility Forecasting.

## Our Verified Contribution

1. **Universal Mean-Reversion Convex Sandwich proving that for mean-reversion rate `alpha <= den` and volatility above long-run mean `theta <= v`, one discrete Euler mean-reverting step `(den - alpha) * v + alpha * theta` stays monotonically trapped inside `[den * theta, den * v]` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mean-Reverting Neural CDE Volatility Discrete Drift-Contraction Sandwich) (Python `0/0/0`, `de107cf9c99ff269`):** exact-Q/integer verification.
