# Sweep #4767 — Bridging Tiled Domain-Specific Languages to CPU Matrix Accelerator via MLIR Nano-Kernels: Constructive Lean 4 Universal Tiled-GEMM Loop-Order Invariance proving total multiply-accumulate operations `(tm * tn) * tk = tm * (tn * tk)` are invariant across tile-loop nestings (`arXiv:2612.04467`)

- **Date (UTC):** 2026-12-04T18:58:25Z
- **Original author(s):** Renato Golin, Julian Oppermann, Frank Schlimbach, Adam Siemieniuk, Arun Thangamani, Alexander Heinecke ([arXiv:2612.04467](https://arxiv.org/abs/2612.04467))
- **Contribution:** `contributions/2026-12-04_mlir-nano-kern-lean` (#4621)
- **Verification:** Python `0/0/0` (`b6ac6bc66ba2d1a2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Tiled-GEMM Loop-Order Invariance proving total multiply-accumulate operations `(tm * tn) * tk = tm * (tn * tk)` are invariant across tile-loop nestings (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MLIR Tiled Matrix Nano-Kernel MAC-Count Associativity Identity) (`0/0/0`):** exact arithmetic audit (`b6ac6bc66ba2d1a2`).
