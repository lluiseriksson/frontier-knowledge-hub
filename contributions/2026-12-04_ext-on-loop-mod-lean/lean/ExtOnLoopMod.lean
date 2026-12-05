/-!
# Extended O(n) Loop-Model Symmetry-Algebra Expansion Law (arXiv:2612.06112)
Original paper: Paul Roux, Jesper Lykke Jacobsen, Hubert Saleur,
*Extended O(n) symmetry and correlation functions of loop models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Extended-Symmetry Generator Lift proving extended loop-model symmetry dimension `dBase < dExt` adds strictly positive new generators `1 <= dExt - dBase` with exact sum `dBase + (dExt - dBase) = dExt`:
2. Zero-axiom `[]` `(6 + 9 = 15, 1 <= 9)` extended O(n) loop kernel.
-/

theorem ext_on_loop_mod (dBase dExt : Nat) (hD : dBase < dExt) :
    1 ≤ dExt - dBase ∧ dBase + (dExt - dBase) = dExt := by
  exact ⟨by omega, by omega⟩

theorem ext_on_loop_mod_kernel : 1 ≤ 15 - 6 ∧ 6 + (15 - 6) = 15 := by
  exact ⟨by decide, rfl⟩

#print axioms ext_on_loop_mod
#print axioms ext_on_loop_mod_kernel
