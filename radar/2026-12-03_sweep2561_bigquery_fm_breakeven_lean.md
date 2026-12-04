# Sweep #2561 — Supporting Time Series and Tabular Foundation Models in BigQuery: Constructive Lean 4 Universal breakeven equivalence proving zero-shot SQL FM total time `n * tFm` beats task-specific train+serve time `tTrain + n * tSmall` IFF `n * (tFm - tSmall) < tTrain` (for `tSmall <= tFm`) (`arXiv:2612.03125`)

- **Date (UTC):** 2026-12-04T02:34:11Z
- **Original author(s):** Haoming Chen, Qiang Hao, Xi Cheng, Haiyang Qi, Jenny Ortiz, Jiashang Liu ([arXiv:2612.03125](https://arxiv.org/abs/2612.03125))
- **Contribution:** `contributions/2026-12-03_bigquery-fm-breakeven-lean` (#2486)
- **Verification:** Python `0/0/0` (`ae2b7a0f0e68a0c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal breakeven equivalence proving zero-shot SQL FM total time `n * tFm` beats task-specific train+serve time `tTrain + n * tSmall` IFF `n * (tFm - tSmall) < tTrain` (for `tSmall <= tFm`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (BigQuery Zero-Shot Foundation Model Query-Horizon Breakeven Criterion) (`0/0/0`):** exact arithmetic audit (`ae2b7a0f0e68a0c7`).
