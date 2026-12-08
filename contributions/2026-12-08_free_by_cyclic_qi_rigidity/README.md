# Non-Quasi-Isometric Rigidity of Free-by-Cyclic Groups (`arXiv:2612.10791`)

**Paper:** *Free-by-cyclic groups are not quasi-isometrically rigid* (Hoang Thanh Nguyen, arXiv:2612.10791).

## Verified Mathematical Content

1. **Gluing Matrices & Shear Regluing (`prop:Gk`, `prop:mainA`):** Exact $\mathrm{GL}_2(\mathbb{Z})$ checks for $A_k = \begin{pmatrix}1 & -k \\ 0 & 1\end{pmatrix}$, $B = \tau A_1 = \begin{pmatrix}1 & -1 \\ -1 & 2\end{pmatrix}$, and $B^{-1} = \begin{pmatrix}2 & 1 \\ 1 & 1\end{pmatrix}$ ($\det = 1$, $B_{22} = 2 \ne 1$).
2. **Slope-Dominance Obstruction (`defn:dominant`, `lem:dominant`, `thm:euler`):** Exact $\mathbb{Q}$ check that $[b_1, b_2] = 0$ in $H_1(F_V;\mathbb{Q})$ while $|\lambda_{e_c} n_{e_c}/m_{e_c}| = r + 1 > 1$ for all shears $\tau_r$, obstructing virtual isomorphism to any free-by-cyclic group.
3. **Free-Group Monodromy Growth:** Word-reduction check on $F(b_1,b_2,s)$ confirming $|\varphi_k^n(s)| = 4|k|n + 1$ and redundant commutator relation $t(s^{-1}cs)t^{-1} = s^{-1}cs$.

## Verification Artifacts

- `verify_free_by_cyclic_qi_rigidity.py` — Pure-stdlib exact verifier (`python -W error`).
- `lean/FreeByCyclicQiRigidity.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).
