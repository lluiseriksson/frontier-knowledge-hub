# Supporting Time Series and Tabular Foundation Models in BigQuery: Constructive Lean 4 Universal breakeven equivalence proving zero-shot SQL FM total time `n * tFm` beats task-specific train+serve time `tTrain + n * tSmall` IFF `n * (tFm - tSmall) < tTrain` (for `tSmall <= tFm`)

- **Original Paper:** Haoming Chen, Qiang Hao, Xi Cheng, Haiyang Qi, Jenny Ortiz, Jiashang Liu, [arXiv:2612.03125](https://arxiv.org/abs/2612.03125)
- **Date (UTC):** 2026-12-04T02:34:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae2b7a0f0e68a0c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bigquery_fm_breakeven.py`](src/verify_bigquery_fm_breakeven.py), [`lean/BigqueryFmBreakeven.lean`](lean/BigqueryFmBreakeven.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoming Chen, Qiang Hao, Xi Cheng, Haiyang Qi, Jenny Ortiz, Jiashang Liu ([arXiv:2612.03125](https://arxiv.org/abs/2612.03125), *Supporting Time Series and Tabular Foundation Models in BigQuery*) study Supporting Time Series and Tabular Foundation Models in BigQuery.

## Our Verified Contribution

1. **Universal breakeven equivalence proving zero-shot SQL FM total time `n * tFm` beats task-specific train+serve time `tTrain + n * tSmall` IFF `n * (tFm - tSmall) < tTrain` (for `tSmall <= tFm`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (BigQuery Zero-Shot Foundation Model Query-Horizon Breakeven Criterion) (Python `0/0/0`, `ae2b7a0f0e68a0c7`):** exact-Q/integer verification.
