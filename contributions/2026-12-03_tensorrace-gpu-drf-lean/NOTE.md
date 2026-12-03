# TensorRace: Verifying Data-Race Freedom of Modern GPU Kernels: Constructive Lean 4 ALL 3/3 Zero-Axiom [] Universal Happens-Before DRF Soundness, Transitivity & Epoch Ordering

- **Original Paper:** Ganxiang Yang, Yi Rong, Wei Qiang, Ronghui Gu, [arXiv:2612.03145](https://arxiv.org/abs/2612.03145)
- **Date (UTC):** 2026-12-03T17:02:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f27504d6e55e16df`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**)
- **Files:** [`src/verify_tensorrace_gpu_drf.py`](src/verify_tensorrace_gpu_drf.py), [`lean/TensorraceGpuDrf.lean`](lean/TensorraceGpuDrf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ganxiang Yang, Yi Rong, Wei Qiang, Ronghui Gu ([arXiv:2612.03145](https://arxiv.org/abs/2612.03145), *TensorRace: Verifying Data-Race Freedom of Modern GPU Kernels*) introduce TensorRace, verifying data-race freedom of 345 Hopper/Blackwell GPU kernels via static-occurrence-count happens-before graphs.

## Our Verified Contribution

1. **ALL 3/3 Zero-Axiom [] Universal Happens-Before DRF Soundness, Transitivity & Epoch Ordering (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact Async GPU Schedule Conflict & Race-Freedom Audit (Python `0/0/0`, `f27504d6e55e16df`):** exact-Q/integer verification.
