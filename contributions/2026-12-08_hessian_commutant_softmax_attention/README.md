# Exact Hessian-Commutant Learning of Orthogonal Multi-Head Softmax Attention (`arXiv:2612.11244`)

- **Cycle:** `#1881` | **Contrib:** `#18392` | **Domain:** `cs.LG` (Deep Learning Theory & Algebraic Linear Algebra)
- **Paper:** *Exact Hessian-Commutant Learning of Orthogonal Multi-Head Softmax Attention*, `arXiv:2612.11244`
- **Python Verifier:** [`verify_hessian_commutant_softmax_attention.py`](./verify_hessian_commutant_softmax_attention.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/HessianCommutantSoftmaxAttention.lean`](./lean/HessianCommutantSoftmaxAttention.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Attention Pullback Hessian Decomposition (`Lem. hessian`):** Orthogonal attention heads satisfy symmetric bilinear rank-2 decompositions $M_j = \sum_{h=1}^H (w_{h,j} v_h^T + v_h w_{h,j}^T)$ with inter-head vanishing $P_g M_j P_h = 0$ ($g \ne h$).
2. **Exact Spectral Commutant Algebra (`Lem. star`, `Thm. splitting`):** Rank-2 symmetric generators $S_i = w_i v^T + v w_i^T$ act irreducibly on each head subspace $U_h$, forcing the joint matrix commutant to collapse identically to head spectral projectors $\mathcal{C}(M) = \{\sum_{h=1}^H c_h P_h\}$.
3. **Vandermonde Moment Separation Threshold (`Lem. moment`, `Thm. exact`):** For $H$ heads, combinations $C(t) = \sum_{k=1}^H t^{k-1} B_k$ achieve $H$ distinct eigenvalues at some integer $t \in \{1, \dots, R_H + 1\}$ where $R_H = (H - 1)\binom{H}{2}$, recovering all $H$ heads using $d$ Hessian + $d$ value evaluations.
