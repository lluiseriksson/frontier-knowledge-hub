# Minimax-Optimal Kernel Two-sample Testing in Sub-quadratic Time: Constructive Lean 4 Universal Block-Kernel Speedup Identity proving block size `B < N` for `1 <= N` samples strictly improves upon quadratic pairwise evaluations `N * B < N * N` with exact avoided kernel calls `N * (N - B)`

- **Original Paper:** Ikjun Choi, Shourya Pandey, Purnamrita Sarkar, [arXiv:2612.05470](https://arxiv.org/abs/2612.05470)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`28857d614df8408a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_subquad_kern_mmd.py`](src/verify_subquad_kern_mmd.py), [`lean/SubquadKernMmd.lean`](lean/SubquadKernMmd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ikjun Choi, Shourya Pandey, Purnamrita Sarkar ([arXiv:2612.05470](https://arxiv.org/abs/2612.05470), *Minimax-Optimal Kernel Two-sample Testing in Sub-quadratic Time*) study Minimax-Optimal Kernel Two-sample Testing in Sub-quadratic Time.

## Our Verified Contribution

1. **Universal Block-Kernel Speedup Identity proving block size `B < N` for `1 <= N` samples strictly improves upon quadratic pairwise evaluations `N * B < N * N` with exact avoided kernel calls `N * (N - B)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sub-Quadratic Kernel Two-Sample Testing Complexity Savings Law) (Python `0/0/0`, `28857d614df8408a`):** exact-Q/integer verification.
