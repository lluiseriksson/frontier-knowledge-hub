# MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation: Constructive Lean 4 Universal readout error triangle decomposition proving signed total pose error `p_pred - p_true` decomposes exactly into backbone latent error plus readout head error `(p_pred - p_mid) + (p_mid - p_true)` bounded by the sum of absolute error bounds

- **Original Paper:** Xiwen Chen, Zelin Li, Zhiruo Zhou, Yinghao Wang, Xiaojun Zhu, Houde Liu, [arXiv:2612.03290](https://arxiv.org/abs/2612.03290)
- **Date (UTC):** 2026-12-04T02:34:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bb440b0a82be5dd8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_metricbridge_pose_err.py`](src/verify_metricbridge_pose_err.py), [`lean/MetricbridgePoseErr.lean`](lean/MetricbridgePoseErr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiwen Chen, Zelin Li, Zhiruo Zhou, Yinghao Wang, Xiaojun Zhu, Houde Liu ([arXiv:2612.03290](https://arxiv.org/abs/2612.03290), *MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation*) study MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation.

## Our Verified Contribution

1. **Universal readout error triangle decomposition proving signed total pose error `p_pred - p_true` decomposes exactly into backbone latent error plus readout head error `(p_pred - p_mid) + (p_mid - p_true)` bounded by the sum of absolute error bounds (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MetricBridge Physical-Unit State Readout Error Triangle Bound) (Python `0/0/0`, `bb440b0a82be5dd8`):** exact-Q/integer verification.
