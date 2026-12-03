# MTP-GPU: Accelerating moment tensor potential evaluation and training on graphics processors: Constructive Lean 4 Universal linear-scaling `O(N)` MD acceleration theorem

- **Original Paper:** Pavel Maslov, Mikhail Logunov, Alexander Shapeev, Nikita Orekhov, [arXiv:2612.03837](https://arxiv.org/abs/2612.03837)
- **Date (UTC):** 2026-12-03T22:40:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d758e1cc1cb9458`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mtp_gpu_speedup.py`](src/verify_mtp_gpu_speedup.py), [`lean/MtpGpuSpeedup.lean`](lean/MtpGpuSpeedup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pavel Maslov, Mikhail Logunov, Alexander Shapeev, Nikita Orekhov ([arXiv:2612.03837](https://arxiv.org/abs/2612.03837), *MTP-GPU: Accelerating moment tensor potential evaluation and training on graphics processors*) study MTP-GPU: Accelerating moment tensor potential evaluation and training on graphics processors.

## Our Verified Contribution

1. **Universal linear-scaling `O(N)` MD acceleration theorem (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`MTP-GPU` Moment Tensor Potentials: Linear-Scaling `O(N)` Speedup Theorem) (Python `0/0/0`, `8d758e1cc1cb9458`):** exact-Q/integer verification.
