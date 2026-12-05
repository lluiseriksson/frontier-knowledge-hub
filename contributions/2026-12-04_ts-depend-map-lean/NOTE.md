# Dependence Maps for Time Series: Constructive Lean 4 Universal Lagged-Pair Cardinality proving a time series of length `tLen` evaluated at positive lag `1 <= hLag < tLen` yields `1 <= tLen - hLag ∧ tLen - hLag < tLen` lagged pairs `(X_t, X_{t+h})` obeying `hLag + (tLen - hLag) = tLen`.

- **Original Paper:** Ivan Medovikov, [arXiv:2612.04858](https://arxiv.org/abs/2612.04858)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`32124bce31ddc451`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ts_depend_map.py`](src/verify_ts_depend_map.py), [`lean/TsDependMap.lean`](lean/TsDependMap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ivan Medovikov ([arXiv:2612.04858](https://arxiv.org/abs/2612.04858), *Dependence Maps for Time Series*) study Dependence Maps for Time Series.

## Our Verified Contribution

1. **Universal Lagged-Pair Cardinality proving a time series of length `tLen` evaluated at positive lag `1 <= hLag < tLen` yields `1 <= tLen - hLag ∧ tLen - hLag < tLen` lagged pairs `(X_t, X_{t+h})` obeying `hLag + (tLen - hLag) = tLen`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-Series Lag-h Dependence-Map Effective Pair-Count Conservation) (Python `0/0/0`, `32124bce31ddc451`):** exact-Q/integer verification.
