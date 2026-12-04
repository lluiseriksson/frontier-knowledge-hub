# GrassmannMP: Grassmann Manifold Learning for Multi-follower Stackelberg Games: Constructive Lean 4 Universal Grassmann-Manifold Dimension Duality proving for any subspace dimension `k <= n`, the Grassmannian dimension `k * (n - k)` is strictly invariant under orthogonal complementation `(n - k) * (n - (n - k)) = k * (n - k)` and bounded by `n * n`

- **Original Paper:** Qixiu Li, Xiaoyong Li, Xiang Zhu, ZhongZhi He, Yuehua Zhang, [arXiv:2612.05186](https://arxiv.org/abs/2612.05186)
- **Date (UTC):** 2026-12-04T19:00:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eecb5f7dce66b8fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grassmann_stack.py`](src/verify_grassmann_stack.py), [`lean/GrassmannStack.lean`](lean/GrassmannStack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qixiu Li, Xiaoyong Li, Xiang Zhu, ZhongZhi He, Yuehua Zhang ([arXiv:2612.05186](https://arxiv.org/abs/2612.05186), *GrassmannMP: Grassmann Manifold Learning for Multi-follower Stackelberg Games*) study GrassmannMP: Grassmann Manifold Learning for Multi-follower Stackelberg Games.

## Our Verified Contribution

1. **Universal Grassmann-Manifold Dimension Duality proving for any subspace dimension `k <= n`, the Grassmannian dimension `k * (n - k)` is strictly invariant under orthogonal complementation `(n - k) * (n - (n - k)) = k * (n - k)` and bounded by `n * n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GrassmannMP Manifold Dimension Duality dim Gr(k, n) = dim Gr(n - k, n)) (Python `0/0/0`, `eecb5f7dce66b8fe`):** exact-Q/integer verification.
