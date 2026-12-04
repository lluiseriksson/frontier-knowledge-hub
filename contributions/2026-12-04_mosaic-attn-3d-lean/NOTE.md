# MosaicAttention: Dual-Pooled Sparse Attention for Accelerating Multi-View 3D Geometry Transformers: Constructive Lean 4 Universal Dual-Pooled Sparse Attention Savings proving attending to `k < n` pooled keys per query (`1 <= n`) strictly reduces attention interactions `n * k < n * n` with exact pruned pairs `n * (n - k)`

- **Original Paper:** Zhizhen Pan, Yufa Zhou, Rui Ding, Xiaoling Zhou, Weize Ma, Jun Lin, Pu Zhao, Xuan Shen, [arXiv:2612.05940](https://arxiv.org/abs/2612.05940)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4da80e247425d12f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mosaic_attn_3d.py`](src/verify_mosaic_attn_3d.py), [`lean/MosaicAttn3d.lean`](lean/MosaicAttn3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhizhen Pan, Yufa Zhou, Rui Ding, Xiaoling Zhou, Weize Ma, Jun Lin, Pu Zhao, Xuan Shen ([arXiv:2612.05940](https://arxiv.org/abs/2612.05940), *MosaicAttention: Dual-Pooled Sparse Attention for Accelerating Multi-View 3D Geometry Transformers*) study MosaicAttention: Dual-Pooled Sparse Attention for Accelerating Multi-View 3D Geometry Transformers.

## Our Verified Contribution

1. **Universal Dual-Pooled Sparse Attention Savings proving attending to `k < n` pooled keys per query (`1 <= n`) strictly reduces attention interactions `n * k < n * n` with exact pruned pairs `n * (n - k)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MosaicAttention Dual-Pooled Sparse vs Dense Attention Cost Bound) (Python `0/0/0`, `4da80e247425d12f`):** exact-Q/integer verification.
