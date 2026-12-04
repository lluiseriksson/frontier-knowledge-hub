# Deep Newton Unfolding Guided Low-Rank Representation for Subspace Clustering: Constructive Lean 4 Universal Rational Quadratic-Contraction Bound proving for any strictly sub-unit error `0 < num < den`, one Newton-squared step strictly contracts the residual `num * num < num * den ∧ num * den < den * den`

- **Original Paper:** Hui Chen, Rui Yu, Xinjie Wang, Xianchao Xiu, Wanquan Liu, [arXiv:2612.05296](https://arxiv.org/abs/2612.05296)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1c00183dc3d0ce0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_newton_lrr_clust.py`](src/verify_newton_lrr_clust.py), [`lean/NewtonLrrClust.lean`](lean/NewtonLrrClust.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hui Chen, Rui Yu, Xinjie Wang, Xianchao Xiu, Wanquan Liu ([arXiv:2612.05296](https://arxiv.org/abs/2612.05296), *Deep Newton Unfolding Guided Low-Rank Representation for Subspace Clustering*) study Deep Newton Unfolding Guided Low-Rank Representation for Subspace Clustering.

## Our Verified Contribution

1. **Universal Rational Quadratic-Contraction Bound proving for any strictly sub-unit error `0 < num < den`, one Newton-squared step strictly contracts the residual `num * num < num * den ∧ num * den < den * den` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Deep Newton Unfolding Low-Rank Subspace Clustering Quadratic Contraction Bound) (Python `0/0/0`, `a1c00183dc3d0ce0`):** exact-Q/integer verification.
