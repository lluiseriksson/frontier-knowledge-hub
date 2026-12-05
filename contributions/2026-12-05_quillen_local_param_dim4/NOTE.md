# Quillen's Local Parameter Conjecture in Mixed Characteristic Dimension Four (arXiv:2610.13469)

- **Author:** Yunpeng Li (CUHK-Shenzhen)
- **Core Results:**
  - **Four-Dimensional Local Quillen Theorem (`Theorem main:quillen`):** For any Noetherian regular local ring `(R, m)` of mixed characteristic with `dim R = 4` and any regular parameter `r in m \ m^2`, every finitely generated projective module over `A = R[1/r]` is free, `Sp_4(A)` acts transitively on unimodular columns of length four, and every determinant orientation on a rank-two projective module admits an inducing basis.
  - **Symplectic Completion Criterion & Vanishing (`Thm bridge:criterion`, `Lemma bridge:support`):** Reduces projective freeness to `H^3_Zar(Spec A, K_4^MW) = 0` and `W_alt(A) = 0` (`dim Spec A <= 3`, infinite residue fields), established via integral degree-two `K`-theory, supported hermitian `K`-theory, and local motivic cohomology.
- **Verification:** `verify_quillen_local_param_dim4.py` + `QuillenLocalParamDim4.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
