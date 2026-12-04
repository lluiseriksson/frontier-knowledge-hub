# Sweep #2792 — MetricBridge: Metric State Readout from a Frozen Embodied Model for Multi-Embodiment Manipulation: Constructive Lean 4 Universal readout error triangle decomposition proving signed total pose error `p_pred - p_true` decomposes exactly into backbone latent error plus readout head error `(p_pred - p_mid) + (p_mid - p_true)` bounded by the sum of absolute error bounds (`arXiv:2612.03290`)

- **Date (UTC):** 2026-12-04T02:34:47Z
- **Original author(s):** Xiwen Chen, Zelin Li, Zhiruo Zhou, Yinghao Wang, Xiaojun Zhu, Houde Liu ([arXiv:2612.03290](https://arxiv.org/abs/2612.03290))
- **Contribution:** `contributions/2026-12-03_metricbridge-pose-err-lean` (#2717)
- **Verification:** Python `0/0/0` (`bb440b0a82be5dd8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal readout error triangle decomposition proving signed total pose error `p_pred - p_true` decomposes exactly into backbone latent error plus readout head error `(p_pred - p_mid) + (p_mid - p_true)` bounded by the sum of absolute error bounds (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MetricBridge Physical-Unit State Readout Error Triangle Bound) (`0/0/0`):** exact arithmetic audit (`bb440b0a82be5dd8`).
