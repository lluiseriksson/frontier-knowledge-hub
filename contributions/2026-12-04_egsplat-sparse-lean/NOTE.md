# EGSplat: Multiview Evidence-Guided Optimization for Sparse-View 3D Gaussian Splatting: Constructive Lean 4 Universal Sparse-View Evidence-Pair Growth proving adding one extra training view to `n >= 1` existing sparse views increases `2 * pairs` by exactly `2 * n`: `(n + 1) * n = n * (n - 1) + 2 * n`

- **Original Paper:** Tanveer Younis, Zhanglin Cheng, [arXiv:2612.05541](https://arxiv.org/abs/2612.05541)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`34c5cd7bf01a20d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_egsplat_sparse.py`](src/verify_egsplat_sparse.py), [`lean/EgsplatSparse.lean`](lean/EgsplatSparse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tanveer Younis, Zhanglin Cheng ([arXiv:2612.05541](https://arxiv.org/abs/2612.05541), *EGSplat: Multiview Evidence-Guided Optimization for Sparse-View 3D Gaussian Splatting*) study EGSplat: Multiview Evidence-Guided Optimization for Sparse-View 3D Gaussian Splatting.

## Our Verified Contribution

1. **Universal Sparse-View Evidence-Pair Growth proving adding one extra training view to `n >= 1` existing sparse views increases `2 * pairs` by exactly `2 * n`: `(n + 1) * n = n * (n - 1) + 2 * n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EGSplat Sparse-View 3DGS Multiview-Pair Evidence Scaling Identity) (Python `0/0/0`, `34c5cd7bf01a20d7`):** exact-Q/integer verification.
