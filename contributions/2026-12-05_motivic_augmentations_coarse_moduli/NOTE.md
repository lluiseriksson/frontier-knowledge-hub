# Coarse Moduli of Motivic Augmentations (arXiv:2609.05670)

- **Author:** Ishai Dan-Cohen (Ben Gurion University)
- **Core Results:**
  - **Motivic Chabauty-Kim via Augmentations:** Uses the factorized map `X(Z) -> Aug(C^*(X))` on mixed motivic cdgas `C^*(X) in CAlg(DM(Z, Q))` without assuming a motivic t-structure, yielding an in-principle effective K-theoretic finiteness criterion: for the complement `X` of the zero-section in an elliptic scheme over `Z = Spec Z \ {s primes}` of Mordell-Weil rank `r`, if `r + s + dim_Q K_2^{(2)}(X) < 4` then `X(Z)` is finite.
  - **Coarse & Refined Representability Criteria (`Proposition IN12 / BB37`, `Proposition BB44`, `Corollary BB45`):** Along the Sullivan/Iwanari filtration `S_i C^*(X)` with linear layers `V^i = Aaug(Sym V_i)`, if `pi_2 V^i(Q) = 0` for `0 <= i <= n-2` then `Aug^n(X)` is representable by a finite-type affine `Q`-scheme with `dim Aug^n(X) <= sum_{i=0}^{n-1} dim pi_0 Hom(V_i[1], Q(0))`; when `pi_2` does not vanish (e.g. `P^2` minus 4 lines where `Q^1 = 0`), a refined presheaf-cokernel torsor criterion gives `pi_0 Aaug^2(X) ~= pi_0 Aaug^1(X)`.
  - **Abelian Scheme / `G_m`-Bundle Theorem (`Theorem IN11`):** Shows `Aug(L^*)` is a trivial `G_m(Z)_Q^v`-torsor over `A(Z)_Q^v`.
- **Verification:** `verify_motivic_augmentations_coarse_moduli.py` + `MotivicAugmentationsCoarseModuli.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).