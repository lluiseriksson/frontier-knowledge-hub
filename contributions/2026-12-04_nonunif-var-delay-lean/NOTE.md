# Beyond Uniform Delays: Structured Memory for Nonlinear Vector Autoregressive Forecasting: Constructive Lean 4 Universal Sparse Non-Uniform Delay Tap Bound proving positive skipped lags `nSkip >= 1` with `kTaps + nSkip = hMax` guarantees `kTaps < hMax`

- **Original Paper:** Gonzalo Uribarri, [arXiv:2612.00374](https://arxiv.org/abs/2612.00374)
- **Date (UTC):** 2026-12-04T12:06:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`47f975a834ffe3aa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nonunif_var_delay.py`](src/verify_nonunif_var_delay.py), [`lean/NonunifVarDelay.lean`](lean/NonunifVarDelay.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gonzalo Uribarri ([arXiv:2612.00374](https://arxiv.org/abs/2612.00374), *Beyond Uniform Delays: Structured Memory for Nonlinear Vector Autoregressive Forecasting*) study Beyond Uniform Delays: Structured Memory for Nonlinear Vector Autoregressive Forecasting.

## Our Verified Contribution

1. **Universal Sparse Non-Uniform Delay Tap Bound proving positive skipped lags `nSkip >= 1` with `kTaps + nSkip = hMax` guarantees `kTaps < hMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Uniform Structured Delay Tap Sparsity Bound) (Python `0/0/0`, `47f975a834ffe3aa`):** exact-Q/integer verification.
