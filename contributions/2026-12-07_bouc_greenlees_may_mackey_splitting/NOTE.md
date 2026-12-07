# A general Greenlees-May splitting principle (arXiv:2405.18885)

- **Authors:** Serge Bouc, Ivo Dell'Ambrogio, Ruben Martos (`math.KT`, `math.AT`, `math.OA`)
- **Pure-stdlib zero-float verifier:** [verify_bouc_greenlees_may_mackey_splitting.py](verify_bouc_greenlees_may_mackey_splitting.py) — `523/523` exact-Q checks pass (`CERT_SHA256=234001ccf6344a355d76afd3c3d6ad2cdfbe9053efac4589321b2a04985396ab`).
  - Verifies exact Burnside ring mark tables and integral multiplication tensors across $C_2, C_3, C_4, V_4, S_3, D_4$, primitive orthogonal idempotents $e_H^G \in \mathbb{Z}[|G|^{-1}] \otimes_\mathbb{Z} B(G)$ (`Thm:intro-splitting`), Brauer quotient transfer vanishing, Mackey double-coset decomposition on $S_3$, and associative skew-group rings $\overline{R}(H) \rtimes_c W_G(H)$.
- **Lean 4.36.0 kernel:** [BoucGreenleesMayMackeySplitting.lean](lean/BoucGreenleesMayMackeySplitting.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
