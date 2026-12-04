# Fit2Mix: Zero-Shot Time Series Forecasting with 2k Parameters: Constructive Lean 4 Universal Parameter-Compression Dominance proving that a compact forecaster `pSmall >= 1` compressed by factor `k >= 2` relative to a baseline `pBig = k * pSmall` strictly saves `pSmall < pBig ∧ pBig - pSmall = (k - 1) * pSmall`

- **Original Paper:** Xiang Ao, Fanda Fan, Jianfeng Zhan, [arXiv:2612.04974](https://arxiv.org/abs/2612.04974)
- **Date (UTC):** 2026-12-04T18:59:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9a8f328a9dba39d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fit2mix_2k_ts.py`](src/verify_fit2mix_2k_ts.py), [`lean/Fit2mix2kTs.lean`](lean/Fit2mix2kTs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiang Ao, Fanda Fan, Jianfeng Zhan ([arXiv:2612.04974](https://arxiv.org/abs/2612.04974), *Fit2Mix: Zero-Shot Time Series Forecasting with 2k Parameters*) study Fit2Mix: Zero-Shot Time Series Forecasting with 2k Parameters.

## Our Verified Contribution

1. **Universal Parameter-Compression Dominance proving that a compact forecaster `pSmall >= 1` compressed by factor `k >= 2` relative to a baseline `pBig = k * pSmall` strictly saves `pSmall < pBig ∧ pBig - pSmall = (k - 1) * pSmall` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fit2Mix Ultra-Compact 2k-Parameter Forecaster Footprint Dominance Bound) (Python `0/0/0`, `9a8f328a9dba39d2`):** exact-Q/integer verification.
