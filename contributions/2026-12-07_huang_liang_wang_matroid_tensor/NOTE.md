# Linking Graphs and Unique Tensor Factorization of Matroids (arXiv:2612.07536)

- **Authors:** Zihao Huang, Weikang Liang, Miao Wang, Suijie Wang (`math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_huang_liang_wang_matroid_tensor.py](verify_huang_liang_wang_matroid_tensor.py) — `10/10` exact $\mathbb{F}_5$-matroid circuit, Kronecker tensor, and Cartesian linking-graph checks pass (`CERT_SHA256=17790888f5528d30a1ca7e38930ce84af128539a9bc7b03e219cdf9d83cafae4`).
  - Enumerates all circuits of $\mathbb{F}_5$-represented matroids $U_{2,3}, U_{2,4}, U_{3,4}$ and their exact Kronecker products $U_{2,3} \otimes U_{2,3}$ (rank $4$, $9$ elements), $U_{2,3} \otimes U_{2,4}$ (rank $4$, $12$ elements), and mixed-circuit $U_{2,3} \otimes U_{3,4}$ (rank $6$, $12$ elements).
  - Directly filters non-linking circuits covered by intersecting chains of smaller circuits and verifies Theorem `thm:linking-graph-intro` edge-for-edge: $\Gamma(M_1 \otimes M_2) = \Gamma(M_1) \mathbin{\square} \Gamma(M_2)$ ($K_3 \mathbin{\square} K_3$, $K_3 \mathbin{\square} K_4$).
- **Lean 4.36.0 kernel:** [HuangLiangWangMatroidTensor.lean](lean/HuangLiangWangMatroidTensor.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
