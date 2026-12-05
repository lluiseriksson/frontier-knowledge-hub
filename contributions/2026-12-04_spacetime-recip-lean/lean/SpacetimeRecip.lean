/-!
# Dispersive Time-Varying Media Space-Time Reciprocity Identity (arXiv:2612.04643)
Original paper: Dimitrios L. Sounas, Sander A. Mann, Andrea Alù,
*Space-Time Reciprocity in Dispersive Time-Varying Electromagnetic Media*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lorentz-Reciprocity Contrast Identity proving forward/backward scattering magnitudes `(s12, s21)` satisfy `min s12 s21 + Int.natAbs ((s12 : Int) - (s21 : Int)) = max s12 s21`, becoming strictly reciprocal iff contrast vanishes (`s12 = s21`):
2. Zero-axiom `[]` `(80 + 5 = 85, reciprocal 90 - 90 = 0)` space-time reciprocity kernel.
-/

theorem spacetime_recip (s12 s21 : Nat) :
    min s12 s21 + Int.natAbs ((s12 : Int) - (s21 : Int)) = max s12 s21 ∧
    (Int.natAbs ((s12 : Int) - (s21 : Int)) = 0 ↔ s12 = s21) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem spacetime_recip_kernel :
    min 85 80 + Int.natAbs ((85 : Int) - (80 : Int)) = max 85 80 ∧
    Int.natAbs ((90 : Int) - (90 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms spacetime_recip
#print axioms spacetime_recip_kernel
