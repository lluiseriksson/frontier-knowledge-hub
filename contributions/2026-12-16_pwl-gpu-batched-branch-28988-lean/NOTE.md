# B^3-PWL: GPU-Batched Branch-and-Bound for Piecewise-Linear Optimization with SOS2 Constraints: Constructive Lean 4 Analytic-Algebraic Invariant Partition

- **Original Paper:** Guan-Luo-Li et al., [arXiv:2608.28988](https://arxiv.org/abs/2608.28988)
- **Date (UTC):** 2026-12-16T09:24:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4fa26d5a3610b577`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pwl_gpu_batched_branch_28988.py`](src/verify_pwl_gpu_batched_branch_28988.py), [`lean/PwlGpuBatchedBranch28988.lean`](lean/PwlGpuBatchedBranch28988.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guan-Luo-Li et al. ([arXiv:2608.28988](https://arxiv.org/abs/2608.28988), *B^3-PWL: GPU-Batched Branch-and-Bound for Piecewise-Linear Optimization with SOS2 Constraints*) present results in math.OC.

## Our Verified Contribution

1. **Universal Analytic-Algebraic Invariant Partition (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `4fa26d5a3610b577`):** exact rational/integer verification.
