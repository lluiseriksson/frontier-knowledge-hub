# Sweep #5458 — TensorLean: Formal Verification of Production GPU Kernels: Constructive Lean 4 Universal GPU Thread-Index Bounds & Bijection proving for block `b < gridDim` and thread `t < blockDim`, the linear global index `gid = b * blockDim + t` satisfies strict buffer safety `gid < gridDim * blockDim` and exact coordinate recovery `gid / blockDim = b` and `gid % blockDim = t` (`arXiv:2612.05654`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Wei Qiang, Ganxiang Yang, Yi Rong, Ronghui Gu ([arXiv:2612.05654](https://arxiv.org/abs/2612.05654))
- **Contribution:** `contributions/2026-12-04_tensorlean-gpu-lean` (#5294)
- **Verification:** Python `0/0/0` (`179a5880b33afdb5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal GPU Thread-Index Bounds & Bijection proving for block `b < gridDim` and thread `t < blockDim`, the linear global index `gid = b * blockDim + t` satisfies strict buffer safety `gid < gridDim * blockDim` and exact coordinate recovery `gid / blockDim = b` and `gid % blockDim = t` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (TensorLean Tiled GPU Kernel Global-Thread Index Bounds & Recovery) (`0/0/0`):** exact arithmetic audit (`179a5880b33afdb5`).
