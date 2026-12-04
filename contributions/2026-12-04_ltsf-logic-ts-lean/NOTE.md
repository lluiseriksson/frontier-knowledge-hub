# L-TSF: A Time Series Forecasting Model Designed via Logical Reasoning: Constructive Lean 4 Universal forecasting-window accounting proving pairing positive historical lookback (`1 <= lIn`) and forecast horizon (`1 <= hOut`) yields total sequence window strictly exceeding each segment (`lIn < lIn + hOut ∧ hOut < lIn + hOut`)

- **Original Paper:** Jianqi Zhang, Xingyu Zhang, Zeen Song, Fanjiang Xu, Wenwen Qiang, [arXiv:2612.01977](https://arxiv.org/abs/2612.01977)
- **Date (UTC):** 2026-12-04T09:44:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`96b092e01ccb6dd2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ltsf_logic_ts.py`](src/verify_ltsf_logic_ts.py), [`lean/LtsfLogicTs.lean`](lean/LtsfLogicTs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianqi Zhang, Xingyu Zhang, Zeen Song, Fanjiang Xu, Wenwen Qiang ([arXiv:2612.01977](https://arxiv.org/abs/2612.01977), *L-TSF: A Time Series Forecasting Model Designed via Logical Reasoning*) study L-TSF: A Time Series Forecasting Model Designed via Logical Reasoning.

## Our Verified Contribution

1. **Universal forecasting-window accounting proving pairing positive historical lookback (`1 <= lIn`) and forecast horizon (`1 <= hOut`) yields total sequence window strictly exceeding each segment (`lIn < lIn + hOut ∧ hOut < lIn + hOut`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (L-TSF Logical Time-Series Lookback-Plus-Horizon Window Conservation) (Python `0/0/0`, `96b092e01ccb6dd2`):** exact-Q/integer verification.
