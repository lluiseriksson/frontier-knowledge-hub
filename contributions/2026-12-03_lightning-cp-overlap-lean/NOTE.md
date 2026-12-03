# Lightning Context Parallel: Constructive Lean 4 Universal Fused-Overlap Latency Window (max(tc, tm) < tc + tm <= 2*max(tc, tm)) & B200 Scaling Kernel

- **Original Paper:** Aryan V S, Guande He, Tianpei Gu, Nan Liu, Chris Rockwell et al., [arXiv:2612.04363](https://arxiv.org/abs/2612.04363)
- **Date (UTC):** 2026-12-03T17:03:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`586733f1909c6735`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lightning_cp_overlap.py`](src/verify_lightning_cp_overlap.py), [`lean/LightningCpOverlap.lean`](lean/LightningCpOverlap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aryan V S, Guande He, Tianpei Gu, Nan Liu, Chris Rockwell et al. ([arXiv:2612.04363](https://arxiv.org/abs/2612.04363), *Lightning Context Parallel*) fuse NVLink Q/K/V peer transfers into FlashAttention-4 kernels, achieving 1.12x, 1.23x, and 1.39x B200 speedups across 2, 4, and 8 GPUs.

## Our Verified Contribution

1. **Universal Fused-Overlap Latency Window (max(tc, tm) < tc + tm <= 2*max(tc, tm)) & B200 Scaling Kernel (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Overlap Dominance & Multi-GPU Speedup Audit (Python `0/0/0`, `586733f1909c6735`):** exact-Q/integer verification.
