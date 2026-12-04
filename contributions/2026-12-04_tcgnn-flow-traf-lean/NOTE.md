# TC-GNN-Flow: Relational Coupling Flows with Calibrated Intervals for Traffic Forecasting: Constructive Lean 4 Universal calibrated-interval inclusion proving any realized traffic flow `y` covered by `[yLo, yHi]` (`yLo <= y <= yHi` on `Int`) splits interval width into nonnegative margins `(y - yLo) + (yHi - y) = yHi - yLo`

- **Original Paper:** YongKyung Oh, [arXiv:2612.02281](https://arxiv.org/abs/2612.02281)
- **Date (UTC):** 2026-12-04T09:44:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc2c79c578b9b86a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tcgnn_flow_traf.py`](src/verify_tcgnn_flow_traf.py), [`lean/TcgnnFlowTraf.lean`](lean/TcgnnFlowTraf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

YongKyung Oh ([arXiv:2612.02281](https://arxiv.org/abs/2612.02281), *TC-GNN-Flow: Relational Coupling Flows with Calibrated Intervals for Traffic Forecasting*) study TC-GNN-Flow: Relational Coupling Flows with Calibrated Intervals for Traffic Forecasting.

## Our Verified Contribution

1. **Universal calibrated-interval inclusion proving any realized traffic flow `y` covered by `[yLo, yHi]` (`yLo <= y <= yHi` on `Int`) splits interval width into nonnegative margins `(y - yLo) + (yHi - y) = yHi - yLo` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TC-GNN-Flow Calibrated Traffic-Forecasting Prediction-Interval Partition) (Python `0/0/0`, `cc2c79c578b9b86a`):** exact-Q/integer verification.
