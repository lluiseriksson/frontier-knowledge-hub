# Groupoid-Equivariant Roe Algebras, `KC_*(-; G, A)` & Universal Modules (arXiv:2609.37679)

- **Author:** Kai Mao
- **Core Results:**
  - **Adjointability & Non-Adjointable `Ad_V` Functoriality (`Thm 1.1`, `Thm 1.2`):** Proves every properly supported locally compact operator between `Z_i, G, A`-modules is adjointable, and that even non-adjointable `G`-equivariant properly supported isometries `V: E_1 -> E_2` induce well-defined `*-`homomorphisms `Ad_V(T) = (V o (V o T)^*)^*` on Roe algebras with `Ad_W o Ad_V = Ad_{W o V}` and `V`-independent `K`-theory maps.
  - **Functorial `KC_*(-; G, A)` & Universal Simplicial Modules (`Thm 1.3`, `Thm main thm existence of universal module`, `Thm 1.4`):** Constructs the equivariant coarse `K`-theory functor `KC_*(Z; G, A) = varinjlim K_*(C^*_G(E, pi))` invariant under close proper maps, and proves proper cocompact `G`-simplicial complexes (including Rips complexes) admit universal geometric modules via equivariant open balanced-product covers.
- **Verification:** `verify_groupoid_roe_coarse_index_k.py` + `GroupoidRoeCoarseIndexK.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
