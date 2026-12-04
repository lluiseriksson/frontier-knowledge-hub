# Sweep #3930 — L-TSF: A Time Series Forecasting Model Designed via Logical Reasoning: Constructive Lean 4 Universal forecasting-window accounting proving pairing positive historical lookback (`1 <= lIn`) and forecast horizon (`1 <= hOut`) yields total sequence window strictly exceeding each segment (`lIn < lIn + hOut ∧ hOut < lIn + hOut`) (`arXiv:2612.01977`)

- **Date (UTC):** 2026-12-04T09:44:36Z
- **Original author(s):** Jianqi Zhang, Xingyu Zhang, Zeen Song, Fanjiang Xu, Wenwen Qiang ([arXiv:2612.01977](https://arxiv.org/abs/2612.01977))
- **Contribution:** `contributions/2026-12-04_ltsf-logic-ts-lean` (#3830)
- **Verification:** Python `0/0/0` (`96b092e01ccb6dd2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal forecasting-window accounting proving pairing positive historical lookback (`1 <= lIn`) and forecast horizon (`1 <= hOut`) yields total sequence window strictly exceeding each segment (`lIn < lIn + hOut ∧ hOut < lIn + hOut`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (L-TSF Logical Time-Series Lookback-Plus-Horizon Window Conservation) (`0/0/0`):** exact arithmetic audit (`96b092e01ccb6dd2`).
