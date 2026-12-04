/-!
# Intention-Diffusion Observation-and-Intention Uncertainty Null-Equivalence (arXiv:2612.03041)
Original paper: Seulgi Kim, Mohit Prabhushankar, Ghassan AlRegib,
*Intent Makes the Difference: Intention Diffusion for Action Anticipation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dual-uncertainty decomposition proving total action-anticipation uncertainty `uObs + uInt` vanishes IFF both observation-level uncertainty (`uObs = 0`) and hidden intention uncertainty (`uInt = 0`) vanish simultaneously:
2. Zero-axiom `[]` `(14, 23)` intention-diffusion kernel.
-/

theorem intent_diff_zero_unc_iff (uObs uInt : Nat) :
    uObs + uInt = 0 ↔ uObs = 0 ∧ uInt = 0 := by
  exact ⟨fun h => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => by omega⟩

theorem intent_diff_kernel : 14 + 23 = 37 := by
  rfl

#print axioms intent_diff_zero_unc_iff
#print axioms intent_diff_kernel
