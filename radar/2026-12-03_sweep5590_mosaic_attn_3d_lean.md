# Sweep #5590 — MosaicAttention: Dual-Pooled Sparse Attention for Accelerating Multi-View 3D Geometry Transformers: Constructive Lean 4 Universal Dual-Pooled Sparse Attention Savings proving attending to `k < n` pooled keys per query (`1 <= n`) strictly reduces attention interactions `n * k < n * n` with exact pruned pairs `n * (n - k)` (`arXiv:2612.05940`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Zhizhen Pan, Yufa Zhou, Rui Ding, Xiaoling Zhou, Weize Ma, Jun Lin, Pu Zhao, Xuan Shen ([arXiv:2612.05940](https://arxiv.org/abs/2612.05940))
- **Contribution:** `contributions/2026-12-04_mosaic-attn-3d-lean` (#5426)
- **Verification:** Python `0/0/0` (`4da80e247425d12f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Dual-Pooled Sparse Attention Savings proving attending to `k < n` pooled keys per query (`1 <= n`) strictly reduces attention interactions `n * k < n * n` with exact pruned pairs `n * (n - k)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MosaicAttention Dual-Pooled Sparse vs Dense Attention Cost Bound) (`0/0/0`):** exact arithmetic audit (`4da80e247425d12f`).
