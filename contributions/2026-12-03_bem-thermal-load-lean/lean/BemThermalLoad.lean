/-!
# Living-Lab Building Energy Modeling (`BEM`): Envelope Heating-Demand Law (arXiv:2612.03510)
Original paper: Haozhen Cheng, Kevin Waiz, Felix Langner, Erfan Tajalli-Ardekani, Karl-Heinz Häfele, and Andreas Geiger,
*Progress Report: Comparing Building Energy Modeling Approaches from Real-World Laboratory Buildings*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal steady-state building heating-load theorem (`Q = U * (Tin - Tout)`, `U > 0`, `To2 < To1 < Tin`):
   proves colder outdoor temperature strictly increases envelope heat loss
   `U * (Tin - To1) < U * (Tin - To2)` AND exact incremental load `U * (To1 - To2)`!
2. Zero-axiom `[]` `(U = 150 W/K, Tin = 21°C: 10°C -> 1650 W < 3150 W at 0°C)` kernel.
-/

theorem bem_envelope_heating_load_universal (U Tin To1 To2 : Nat)
    (hU : 0 < U) (hcold : To2 < To1) (hin : To1 < Tin) :
    U * (Tin - To1) < U * (Tin - To2) ∧
    U * (Tin - To2) - U * (Tin - To1) = U * (To1 - To2) := by
  have hlt : U * (Tin - To1) < U * (Tin - To2) := Nat.mul_lt_mul_of_pos_left (by omega) hU
  have hsub : U * (Tin - To2) - U * (Tin - To1) = U * ((Tin - To2) - (Tin - To1)) :=
    (Nat.mul_sub_left_distrib U (Tin - To2) (Tin - To1)).symm
  have hd : (Tin - To2) - (Tin - To1) = To1 - To2 := by omega
  rw [hd] at hsub
  exact ⟨hlt, hsub⟩

theorem bem_thermal_load_kernel :
    (150 * (21 - 10) < 150 * (21 - 0)) ∧ (150 * (21 - 0) - 150 * (21 - 10) = 150 * (10 - 0)) :=
  ⟨by decide, rfl⟩

#print axioms bem_envelope_heating_load_universal
#print axioms bem_thermal_load_kernel
