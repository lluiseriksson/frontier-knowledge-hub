# Sweep #3855 — TC-GNN-Flow: Relational Coupling Flows with Calibrated Intervals for Traffic Forecasting: Constructive Lean 4 Universal calibrated-interval inclusion proving any realized traffic flow `y` covered by `[yLo, yHi]` (`yLo <= y <= yHi` on `Int`) splits interval width into nonnegative margins `(y - yLo) + (yHi - y) = yHi - yLo` (`arXiv:2612.02281`)

- **Date (UTC):** 2026-12-04T09:44:19Z
- **Original author(s):** YongKyung Oh ([arXiv:2612.02281](https://arxiv.org/abs/2612.02281))
- **Contribution:** `contributions/2026-12-04_tcgnn-flow-traf-lean` (#3755)
- **Verification:** Python `0/0/0` (`cc2c79c578b9b86a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal calibrated-interval inclusion proving any realized traffic flow `y` covered by `[yLo, yHi]` (`yLo <= y <= yHi` on `Int`) splits interval width into nonnegative margins `(y - yLo) + (yHi - y) = yHi - yLo` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (TC-GNN-Flow Calibrated Traffic-Forecasting Prediction-Interval Partition) (`0/0/0`):** exact arithmetic audit (`cc2c79c578b9b86a`).
