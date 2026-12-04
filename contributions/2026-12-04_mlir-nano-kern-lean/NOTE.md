# Bridging Tiled Domain-Specific Languages to CPU Matrix Accelerator via MLIR Nano-Kernels: Constructive Lean 4 Universal Tiled-GEMM Loop-Order Invariance proving total multiply-accumulate operations `(tm * tn) * tk = tm * (tn * tk)` are invariant across tile-loop nestings

- **Original Paper:** Renato Golin, Julian Oppermann, Frank Schlimbach, Adam Siemieniuk, Arun Thangamani, Alexander Heinecke, [arXiv:2612.04467](https://arxiv.org/abs/2612.04467)
- **Date (UTC):** 2026-12-04T18:58:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b6ac6bc66ba2d1a2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mlir_nano_kern.py`](src/verify_mlir_nano_kern.py), [`lean/MlirNanoKern.lean`](lean/MlirNanoKern.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Renato Golin, Julian Oppermann, Frank Schlimbach, Adam Siemieniuk, Arun Thangamani, Alexander Heinecke ([arXiv:2612.04467](https://arxiv.org/abs/2612.04467), *Bridging Tiled Domain-Specific Languages to CPU Matrix Accelerator via MLIR Nano-Kernels*) study Bridging Tiled Domain-Specific Languages to CPU Matrix Accelerator via MLIR Nano-Kernels.

## Our Verified Contribution

1. **Universal Tiled-GEMM Loop-Order Invariance proving total multiply-accumulate operations `(tm * tn) * tk = tm * (tn * tk)` are invariant across tile-loop nestings (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MLIR Tiled Matrix Nano-Kernel MAC-Count Associativity Identity) (Python `0/0/0`, `b6ac6bc66ba2d1a2`):** exact-Q/integer verification.
