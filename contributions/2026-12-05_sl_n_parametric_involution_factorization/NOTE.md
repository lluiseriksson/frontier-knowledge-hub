# Parametric Decompositions of `SL_n(C(T))` & `SL_n(O(X))` into Involutions (arXiv:2609.26808)

- **Authors:** Gaofeng Huang, Frank Kutzschebauch, Tran Nam Son, Truong Huu Dung (Math. Ann.)
- **Core Results:**
  - **Null-Homotopy Equivalence (`Thms main-continuous, main-holomorphic`):** Proves an element of `SL_n(C(T))` (normal finite-dimensional `T`) or `SL_n(O(X))` (reduced Stein space `X`) is a finite product of continuous/holomorphic involutions if and only if it is null-homotopic, with uniform bounds depending only on matrix rank `n` and parameter dimension.
  - **Explicit Involution Null-Homotopies & Unipotent Decomposition (`Prop necessary`, `Thm vaserstein`):** Exhibits explicit determinant-preserving homotopies `H^-(A, t) in S^-` (`det = -1`) and `H^+(A, t) in S^+` (`det = +1`) on every eigenvalue-multiplicity stratum `Omega_k`, combined with parametric unitriangular factorization and `2`-involution elementary decompositions.
- **Verification:** `verify_sl_n_parametric_involution_factorization.py` + `SlNParametricInvolutionFactorization.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
