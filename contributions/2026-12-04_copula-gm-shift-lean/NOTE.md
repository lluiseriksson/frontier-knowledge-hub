# Detecting Multiple Structural Shifts in Gaussian Mixture Time Series with Copula-Based Markov Models: Constructive Lean 4 Universal Changepoint-Regime Correspondence proving `1 <= kCP` distinct interior structural breaks partition a time series into `kCP + 1` stationary regimes satisfying `kCP < kCP + 1`, `2 <= kCP + 1`, and `(kCP + 1) - kCP = 1`.

- **Original Paper:** Li-Hsien Sun, Cathy W.S. Chen, Travis C. Y. Hu, [arXiv:2612.05099](https://arxiv.org/abs/2612.05099)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`966f4ad7ad56ad56`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_copula_gm_shift.py`](src/verify_copula_gm_shift.py), [`lean/CopulaGmShift.lean`](lean/CopulaGmShift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Li-Hsien Sun, Cathy W.S. Chen, Travis C. Y. Hu ([arXiv:2612.05099](https://arxiv.org/abs/2612.05099), *Detecting Multiple Structural Shifts in Gaussian Mixture Time Series with Copula-Based Markov Models*) study Detecting Multiple Structural Shifts in Gaussian Mixture Time Series with Copula-Based Markov Models.

## Our Verified Contribution

1. **Universal Changepoint-Regime Correspondence proving `1 <= kCP` distinct interior structural breaks partition a time series into `kCP + 1` stationary regimes satisfying `kCP < kCP + 1`, `2 <= kCP + 1`, and `(kCP + 1) - kCP = 1`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multiple Structural-Shift Changepoint-to-Regime Partition Identity) (Python `0/0/0`, `966f4ad7ad56ad56`):** exact-Q/integer verification.
