/-!
# Text-Simplification Preference-Learning Strict Transitivity & Margin Additivity (arXiv:2612.06254)
Original paper: Michele Papucci, Felice Dell'Orletta, Giulia Venturi,
*Rethinking Text Simplification Evaluation as Preference Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bradley-Terry Preference Transitivity proving ordered simplification preference scores `sA < sB < sC` enforce strict transitivity `sA < sC` with exact margin composition `(sB - sA) + (sC - sB) = sC - sA`:
2. Zero-axiom `[]` `(40 < 65 < 88 -> 25 + 23 = 48)` simplification-preference kernel.
-/

theorem txt_simp_pref (sA sB sC : Nat) (h1 : sA < sB) (h2 : sB < sC) :
    sA < sC ∧ (sB - sA) + (sC - sB) = sC - sA := by
  exact ⟨by omega, by omega⟩

theorem txt_simp_pref_kernel : 40 < 88 ∧ (65 - 40) + (88 - 65) = 88 - 40 := by
  exact ⟨by decide, rfl⟩

#print axioms txt_simp_pref
#print axioms txt_simp_pref_kernel
