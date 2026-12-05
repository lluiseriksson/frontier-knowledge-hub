# Sweep #6581 — Dependence Maps for Time Series: Constructive Lean 4 Universal Lagged-Pair Cardinality proving a time series of length `tLen` evaluated at positive lag `1 <= hLag < tLen` yields `1 <= tLen - hLag ∧ tLen - hLag < tLen` lagged pairs `(X_t, X_{t+h})` obeying `hLag + (tLen - hLag) = tLen`. (`arXiv:2612.04858`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Ivan Medovikov ([arXiv:2612.04858](https://arxiv.org/abs/2612.04858))
- **Contribution:** `contributions/2026-12-04_ts-depend-map-lean` (#6320)
- **Verification:** Python `0/0/0` (`32124bce31ddc451`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Lagged-Pair Cardinality proving a time series of length `tLen` evaluated at positive lag `1 <= hLag < tLen` yields `1 <= tLen - hLag ∧ tLen - hLag < tLen` lagged pairs `(X_t, X_{t+h})` obeying `hLag + (tLen - hLag) = tLen`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Time-Series Lag-h Dependence-Map Effective Pair-Count Conservation) (`0/0/0`):** exact arithmetic audit (`32124bce31ddc451`).
