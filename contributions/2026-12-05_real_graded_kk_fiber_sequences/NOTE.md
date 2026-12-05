# Higher Categorical Graded Bivariant K-Theory for Real C\*-Algebras & ABS/van Daele Fiber Sequences (arXiv:2610.17060)

- **Author:** Anupam Datta (Universität Göttingen)
- **Core Results:**
  - **Graded `KK` & `E` via Coalgebra Comodules (Section 4):** Refines graded `G`-equivariant Real `KK`- and `E`-theory into stable `infinity`-categories `KK^G_{!,infty}` (and graded `widehat{KK}^G_{!,infty}`) via comodules over the distinguished cocommutative coalgebra `S` in `KK^{G x C_2}_{!,infty}`, showing graded `KK`/`E` are not direct Dwyer-Kan localizations of graded `C^*`-algebras.
  - **ABS & van Daele Fiber Sequences (`Thm thm: intro endo`, `Prop prop: omnibus graded k-theory`):** Establishes natural fiber sequences `K(A_u) ->^1 K^{C_2}(A) ->^2 hat{K}(A)` (ABS) and `hat{K}(A) ->^3 K^{C_2}(A) ->^4 K((A hat-tensor Cl^{0,2})_u)` (van Daele) splitting when inner graded, plus explicit `K_0` endomorphisms (`3 o 2`, `2 o 3`, `4 o 1`, `1 o 4`) and the `hat{K}_0(S) ~= Z e (+) Z u` involution `alpha_*(u) = -u`, `alpha_*(e) = e - u`.
- **Verification:** `verify_real_graded_kk_fiber_sequences.py` + `RealGradedKkFiberSequences.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
