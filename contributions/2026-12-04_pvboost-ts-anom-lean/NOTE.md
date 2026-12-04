# PVBoost: Posterior-Calibrated Variance Boosting for Time-Series Anomaly Detection: Constructive Lean 4 Universal Anomaly-Variance Separation proving positive variance boost `boost >= 1` with `vNorm + boost = vAnom` enforces `vNorm < vAnom`

- **Original Paper:** Qinghua Liu, John Paparrizos, [arXiv:2612.04721](https://arxiv.org/abs/2612.04721)
- **Date (UTC):** 2026-12-04T18:59:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d1a232d6e0db7dc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pvboost_ts_anom.py`](src/verify_pvboost_ts_anom.py), [`lean/PvboostTsAnom.lean`](lean/PvboostTsAnom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qinghua Liu, John Paparrizos ([arXiv:2612.04721](https://arxiv.org/abs/2612.04721), *PVBoost: Posterior-Calibrated Variance Boosting for Time-Series Anomaly Detection*) study PVBoost: Posterior-Calibrated Variance Boosting for Time-Series Anomaly Detection.

## Our Verified Contribution

1. **Universal Anomaly-Variance Separation proving positive variance boost `boost >= 1` with `vNorm + boost = vAnom` enforces `vNorm < vAnom` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PVBoost Posterior-Calibrated Anomaly Variance-Separation Bound) (Python `0/0/0`, `8d1a232d6e0db7dc`):** exact-Q/integer verification.
