# Attention to Quantiles: Statistical Theory for Regularized SGD: Constructive Lean 4 Universal cleared-denominator pinball quantile-loss theorem (`0 < t < D`, `pinball t D e := if 0 ≤ e then t * e else (t - D) * e`)

- **Original Paper:** Junyu Chen, Weining Wang, Ziyang Wei, Wei Biao Wu, [arXiv:2612.02713](https://arxiv.org/abs/2612.02713)
- **Date (UTC):** 2026-12-03T22:41:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3fc59515ee27b57e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quantile_pinball.py`](src/verify_quantile_pinball.py), [`lean/QuantilePinball.lean`](lean/QuantilePinball.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junyu Chen, Weining Wang, Ziyang Wei, Wei Biao Wu ([arXiv:2612.02713](https://arxiv.org/abs/2612.02713), *Attention to Quantiles: Statistical Theory for Regularized SGD*) study Attention to Quantiles: Statistical Theory for Regularized SGD.

## Our Verified Contribution

1. **Universal cleared-denominator pinball quantile-loss theorem (`0 < t < D`, `pinball t D e := if 0 ≤ e then t * e else (t - D) * e`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Attention to Quantiles (Regularized SGD): Pinball-Loss Non-Negativity & Zero-Iff) (Python `0/0/0`, `3fc59515ee27b57e`):** exact-Q/integer verification.
