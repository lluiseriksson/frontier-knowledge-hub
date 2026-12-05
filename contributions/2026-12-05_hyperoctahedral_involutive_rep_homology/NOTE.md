# Representation Homology of Involutive Algebras & Hyperoctahedral Homology (arXiv:2610.14278)

- **Authors:** Yuri Berest, Ajay C. Ramadoss, John Wood
- **Core Results:**
  - **Hyperoctahedral = Involutive Representation Homology (`Theorem T1a`):** Over a characteristic-0 field `k`, constructs the involutive derived character map `HO_*(A) -> HR^{ob}_*(A, k)` and proves it is an isomorphism of graded commutative algebras for every simplicial involutive algebra `A`.
  - **Enveloping Algebras, `U gl_n(k)` & Group Algebras (`Thm houainv`, `Cor hosym`, `Cor hougl`, `Thm Tgroups`, `Cor Cgroups`):** Evaluates `HO_*(U a) ~= Lambda_k[H~^{ev}_{*+1}(a; k)]`, separates `xi_{4j+1}` (odd powers `Lambda^{odd}`) from `xi_{4j+3}` (`Lambda`) for `U gl_n(k)`, generalizes Dold-Thom representation homology to arbitrary diagonalizable group schemes `D_k(A)`, and yields `HO_*(k[Gamma]) ~= k[H_1(B Gamma; Z/2)]`.
- **Verification:** `verify_hyperoctahedral_involutive_rep_homology.py` + `HyperoctahedralInvolutiveRepHomology.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
