# TensorLean: Formal Verification of Production GPU Kernels: Constructive Lean 4 Universal GPU Thread-Index Bounds & Bijection proving for block `b < gridDim` and thread `t < blockDim`, the linear global index `gid = b * blockDim + t` satisfies strict buffer safety `gid < gridDim * blockDim` and exact coordinate recovery `gid / blockDim = b` and `gid % blockDim = t`

- **Original Paper:** Wei Qiang, Ganxiang Yang, Yi Rong, Ronghui Gu, [arXiv:2612.05654](https://arxiv.org/abs/2612.05654)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`179a5880b33afdb5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tensorlean_gpu.py`](src/verify_tensorlean_gpu.py), [`lean/TensorleanGpu.lean`](lean/TensorleanGpu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wei Qiang, Ganxiang Yang, Yi Rong, Ronghui Gu ([arXiv:2612.05654](https://arxiv.org/abs/2612.05654), *TensorLean: Formal Verification of Production GPU Kernels*) study TensorLean: Formal Verification of Production GPU Kernels.

## Our Verified Contribution

1. **Universal GPU Thread-Index Bounds & Bijection proving for block `b < gridDim` and thread `t < blockDim`, the linear global index `gid = b * blockDim + t` satisfies strict buffer safety `gid < gridDim * blockDim` and exact coordinate recovery `gid / blockDim = b` and `gid % blockDim = t` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TensorLean Tiled GPU Kernel Global-Thread Index Bounds & Recovery) (Python `0/0/0`, `179a5880b33afdb5`):** exact-Q/integer verification.
