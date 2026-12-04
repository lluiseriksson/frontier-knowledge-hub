# DREP: Diffusion Response and Evolution Profiles for Multivariate Time Series Anomaly Detection: Constructive Lean 4 Universal Channel-Aggregated Anomaly Separation proving a normal 3-channel response sum `c1 + c2 + c3 <= tau` and an anomalous evolution spike `tau < a1 + a2 + a3` guarantee strict separability `c1 + c2 + c3 < a1 + a2 + a3`

- **Original Paper:** Xu Su, Tao Jin, Guohao Wang, Zhengwei Gu, Shanqing Yu, Qi Xuan, Songtao Peng, [arXiv:2612.05681](https://arxiv.org/abs/2612.05681)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`192dcb5c99ae4525`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_drep_mts_anom.py`](src/verify_drep_mts_anom.py), [`lean/DrepMtsAnom.lean`](lean/DrepMtsAnom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xu Su, Tao Jin, Guohao Wang, Zhengwei Gu, Shanqing Yu, Qi Xuan, Songtao Peng ([arXiv:2612.05681](https://arxiv.org/abs/2612.05681), *DREP: Diffusion Response and Evolution Profiles for Multivariate Time Series Anomaly Detection*) study DREP: Diffusion Response and Evolution Profiles for Multivariate Time Series Anomaly Detection.

## Our Verified Contribution

1. **Universal Channel-Aggregated Anomaly Separation proving a normal 3-channel response sum `c1 + c2 + c3 <= tau` and an anomalous evolution spike `tau < a1 + a2 + a3` guarantee strict separability `c1 + c2 + c3 < a1 + a2 + a3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DREP Multivariate Diffusion-Response Anomaly Separation Bound) (Python `0/0/0`, `192dcb5c99ae4525`):** exact-Q/integer verification.
