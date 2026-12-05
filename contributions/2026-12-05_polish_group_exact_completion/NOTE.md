# Polish Group Exact Completion and Approximately Multiplicative Lifts (arXiv:2608.13693)

- **Paper:** Martino Lupini, *The exact completion of the category of Polish groups and approximately multiplicative lifts*, arXiv:2608.13693 (`math.LO`, `math.GR`, `math.CT`, `math.KT`).
- **Core Results:**
  1. **Exact Completion (`Ex(P) ≃ PC`):** The regular/exact completion of the category `P` of Polish groups is equivalent to the exact homological category `PC` of groups with a Polish cover `G/N` and Borel-definable homomorphisms (whose lifted graph `Γ^(f) ⊆ G × H` is a Polish subgroup satisfying relational totality and compatibility).
  2. **Thick and Regular Subcategories:** For any thick subcategory `S ⊆ P`, `Ex(S)` is the full subcategory of `S`-groups with a Polish cover, using `1 → N → E_N^G → G → 1`; for general regular `S`, morphisms are `S`-definable homomorphisms.
  3. **Rectangular Fusion & Four-Corner Identity:** By Baire category rectangular fusion on `c(u, v) = f(u) f(v) f(uv)^{-1}`, defining the translated lift `g(t) = f(b) f(ab)^{-1} f(atb) f(b)^{-1}` gives the four-corner defect identity
     `δg(x,y) = f(a)^{-1} A_x R_x B_y R_x^{-1} E_{x,y}^{-1} f(a)`
     where `A_x = c_{00} c_{x0}^{-1}`, `B_y = c_{00} c_{0y}^{-1}`, `E_{x,y} = c_{00} c_{xy}^{-1}`, and `R_x = f(ax) f(a)^{-1}`.
  4. **Approximately Multiplicative Borel Lifts:** Whenever `M` has a basis of `H`-closed identity neighborhoods (in particular when `M` is locally compact), every homomorphism `G/N → H/M` with a locally continuous Borel lift admits an approximately multiplicative, locally continuous Borel lift (and locally bounded if `G` is locally compact).
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_polish_group_exact_completion.py`) checking lifted graphs `Γ^(f)` in finite quotients, relational compatibility `TE_N^G = T = E_M^H T`, and the nonabelian four-corner identity over `S_3`, `S_4`, and Heisenberg groups `Heis(Z/pZ)`.
  - Axiom-free Lean 4.36.0 formalization (`PolishGroupExactCompletion.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
