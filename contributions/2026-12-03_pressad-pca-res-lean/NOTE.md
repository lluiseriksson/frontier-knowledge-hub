# PRESS-AD: PCA Residuals for Encoder Supervision and Scoring in Few-Shot Industrial Anomaly Detection: Constructive Lean 4 Universal PCA-residual zero-anomaly equivalence proving under orthogonal energy conservation `eProj + eRes = eTot`, the anomaly residual vanishes (`eRes = 0`) IFF the normal PCA subspace captures 100% of feature energy (`eProj = eTot`)

- **Original Paper:** Bang An, Yuhang Liu, Bingyang Guo, Jianing Duan, Haoyuan Li, Ruiyun Yu, [arXiv:2612.03160](https://arxiv.org/abs/2612.03160)
- **Date (UTC):** 2026-12-04T04:51:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f3313e27dd9c2682`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pressad_pca_res.py`](src/verify_pressad_pca_res.py), [`lean/PressadPcaRes.lean`](lean/PressadPcaRes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bang An, Yuhang Liu, Bingyang Guo, Jianing Duan, Haoyuan Li, Ruiyun Yu ([arXiv:2612.03160](https://arxiv.org/abs/2612.03160), *PRESS-AD: PCA Residuals for Encoder Supervision and Scoring in Few-Shot Industrial Anomaly Detection*) study PRESS-AD: PCA Residuals for Encoder Supervision and Scoring in Few-Shot Industrial Anomaly Detection.

## Our Verified Contribution

1. **Universal PCA-residual zero-anomaly equivalence proving under orthogonal energy conservation `eProj + eRes = eTot`, the anomaly residual vanishes (`eRes = 0`) IFF the normal PCA subspace captures 100% of feature energy (`eProj = eTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PRESS-AD PCA Subspace-Residual Orthogonal Energy Conservation) (Python `0/0/0`, `f3313e27dd9c2682`):** exact-Q/integer verification.
