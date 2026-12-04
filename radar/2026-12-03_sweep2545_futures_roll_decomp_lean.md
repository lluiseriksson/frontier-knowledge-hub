# Sweep #2545 — Contract Rolls Change the Persistence Benchmark for Commodity Futures Forecasts: Constructive Lean 4 Universal contract-roll forecast-error shift identity (`((pCur + roll) - f) - (pCur - f) = roll`) proving persistence (`f = pCur`) incurs exact spurious error `roll` under cross-contract scoring (`arXiv:2612.04031`)

- **Date (UTC):** 2026-12-04T02:34:09Z
- **Original author(s):** Abhijit Gupta ([arXiv:2612.04031](https://arxiv.org/abs/2612.04031))
- **Contribution:** `contributions/2026-12-03_futures-roll-decomp-lean` (#2470)
- **Verification:** Python `0/0/0` (`1fec8529f1258c53`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal contract-roll forecast-error shift identity (`((pCur + roll) - f) - (pCur - f) = roll`) proving persistence (`f = pCur`) incurs exact spurious error `roll` under cross-contract scoring (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Commodity Futures Contract-Roll Forecast Error Decomposition) (`0/0/0`):** exact arithmetic audit (`1fec8529f1258c53`).
