# Products in `KK`- and `E`-Theory (arXiv:2609.04795)

- **Authors:** Ulrich Bunke, Benjamin Dünzinger (Universität Regensburg)
- **Core Results:**
  - **Dwyer-Kan Construction for Arbitrary `C^*`-Algebras (`Definition okhperthtrege`):** Defines `e: C*Alg^nu -> E` and `kk: C*Alg^nu -> KK` on ALL (not necessarily separable) `C^*`-algebras via Dwyer-Kan localization at `E`-/`KK`-equivalences with calculi of fractions, agreeing with classical models on separable algebras.
  - **Countable Products of `K`-Stable `C^*`-Algebras (`Theorem hrrthregrt`):** Proves `e(prod_{i in I} A_i) -> prod_{i in I} e(A_i)` and `kk(prod_{i in I} A_i) -> prod_{i in I} kk(A_i)` are equivalences for every countable family of `K`-stable `C^*`-algebras `(A_i)_{i in I}`, whereas general infinite products fail preservation (while arbitrary coproducts are always preserved).
  - **Failure of Bootstrap Closure & Compact Maps (`Theorem hopkethretgertg`):** Shows via `otimes_{max}` and Künneth failure that `prod_N e(C)` and `prod_N kk(C)` do NOT belong to the `E`-/`KK`-theoretic bootstrap classes (`Mod_{KU}(Sp)`), and `K^E = map_E(e(C), -)` fails to preserve all compact maps.
- **Verification:** `verify_kk_e_theory_countable_products.py` + `KkETheoryCountableProducts.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).