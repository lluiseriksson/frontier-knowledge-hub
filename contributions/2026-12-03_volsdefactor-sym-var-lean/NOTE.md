# VolSDEFactor: Learning Symbolic Factors for Stochastic Volatility Forecasting: Constructive Lean 4 Universal discrete mean-reverting variance update theorem proving that for positive scale `D > 0` and step `0 <= alpha <= D`, `D * v0 + alpha * (theta - v0)` stays sandwiched between `D * v0` and `D * theta` whenever `v0 <= theta`

- **Original Paper:** Sayan Dhan, Selvaraju Natarajan, [arXiv:2612.03947](https://arxiv.org/abs/2612.03947)
- **Date (UTC):** 2026-12-04T02:34:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`68ef60651ac67a4f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_volsdefactor_sym_var.py`](src/verify_volsdefactor_sym_var.py), [`lean/VolsdefactorSymVar.lean`](lean/VolsdefactorSymVar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sayan Dhan, Selvaraju Natarajan ([arXiv:2612.03947](https://arxiv.org/abs/2612.03947), *VolSDEFactor: Learning Symbolic Factors for Stochastic Volatility Forecasting*) study VolSDEFactor: Learning Symbolic Factors for Stochastic Volatility Forecasting.

## Our Verified Contribution

1. **Universal discrete mean-reverting variance update theorem proving that for positive scale `D > 0` and step `0 <= alpha <= D`, `D * v0 + alpha * (theta - v0)` stays sandwiched between `D * v0` and `D * theta` whenever `v0 <= theta` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VolSDEFactor Mean-Reverting Variance Step Preservation) (Python `0/0/0`, `68ef60651ac67a4f`):** exact-Q/integer verification.
