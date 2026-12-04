# Contract Rolls Change the Persistence Benchmark for Commodity Futures Forecasts: Constructive Lean 4 Universal contract-roll forecast-error shift identity (`((pCur + roll) - f) - (pCur - f) = roll`) proving persistence (`f = pCur`) incurs exact spurious error `roll` under cross-contract scoring

- **Original Paper:** Abhijit Gupta, [arXiv:2612.04031](https://arxiv.org/abs/2612.04031)
- **Date (UTC):** 2026-12-04T02:34:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1fec8529f1258c53`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_futures_roll_decomp.py`](src/verify_futures_roll_decomp.py), [`lean/FuturesRollDecomp.lean`](lean/FuturesRollDecomp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abhijit Gupta ([arXiv:2612.04031](https://arxiv.org/abs/2612.04031), *Contract Rolls Change the Persistence Benchmark for Commodity Futures Forecasts*) study Contract Rolls Change the Persistence Benchmark for Commodity Futures Forecasts.

## Our Verified Contribution

1. **Universal contract-roll forecast-error shift identity (`((pCur + roll) - f) - (pCur - f) = roll`) proving persistence (`f = pCur`) incurs exact spurious error `roll` under cross-contract scoring (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Commodity Futures Contract-Roll Forecast Error Decomposition) (Python `0/0/0`, `1fec8529f1258c53`):** exact-Q/integer verification.
