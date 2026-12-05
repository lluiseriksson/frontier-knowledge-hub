# Coanalyticity of Reduced K-Theory on Free Tensor Algebras (arXiv:2610.41566)

- **Author:** Li He
- **Core Results:**
  - **Theorem A & Theorem B (Land-Tamme for Continuous Exact Monads):** Formulates `boxtimes` (`T = T_1 x_M T_2`) and `odot` (`T_1 odot_T^M T_2`) constructions for continuous exact monads `Alg_{E_1}(Fun^L(C, C))` on dualizable stable `∞`-categories, producing motivic pullback squares for all localizing invariants `E : Pr^dual_st -> E` compatible with base change.
  - **Theorem C (Efimov's Coanalyticity Question):** Defines modified `rho`-analyticity (lowering the Goodwillie convergence connectivity threshold from `rho + 2` to `rho + 1`) and proves that `Phi_R(M, alpha) = cofib(K(LMod_R(C)) -> K(Mod_{T_R^{def}(M, alpha)}(C)))` is modified `1`-coanalytic (and modified `2`-coanalytic when `R[1]` is left `t`-exact).
- **Verification:** `verify_coanalytic_k_free_tensor_monads.py` + `CoanalyticKFreeTensorMonads.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
