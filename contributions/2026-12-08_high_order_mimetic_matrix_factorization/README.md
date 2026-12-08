# High-Order Structure-Preserving Mimetic Matrix Factorization (arXiv:2612.08039)

- **Source:** Chenyang Wang, Yan Xu, *A unified analysis framework for high-order structure-preserving mimetic difference methods* ([arXiv:2612.08039](https://arxiv.org/abs/2612.08039))
- **Python verifier:** [verify_high_order_mimetic_matrix_factorization.py](verify_high_order_mimetic_matrix_factorization.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [HighOrderMimeticMatrixFactorization.lean](lean/HighOrderMimeticMatrixFactorization.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Exact matrix factorization Theorem `thm.decomp.G`: $K$th-order mimetic operators factorize cleanly through second-order staggered operators $\mathcal{G} = \mathsf{L}\mathsf{G} = \mathsf{G}\mathsf{R}$ and $\mathcal{D} = \mathsf{R}\mathsf{D} = \mathsf{D}\mathsf{L}$ via symmetric Toeplitz operators $\mathsf{L}, \mathsf{R}$.
2. Derives exact $K=4$ and $K=6$ mimetic weights and Toeplitz symbols, confirming periodic matrix products $\mathsf{L}\mathsf{G}_2 = \mathcal{G}_K = \mathsf{G}_2\mathsf{R}$, $\mathcal{D}_K = \mathsf{R}\mathsf{D}_2 = \mathsf{D}_2\mathsf{L}$, and skew-adjointness $\mathcal{G}_4 = -\mathcal{D}_4^T$.
3. Establishes $h$-independent Gershgorin strict diagonal dominance ($2(|m_1|+|m_2|) < |m_0|$) underlying $O(h^K)$ a priori error bounds.
