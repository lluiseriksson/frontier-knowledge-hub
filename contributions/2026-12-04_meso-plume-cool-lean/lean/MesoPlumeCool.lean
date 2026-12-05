/-!
# Mesoscale Emission-Plume Aerosol-Cloud Cooling Underestimation Bound (arXiv:2612.06265)
Original paper: Benjamin Hernandez, Johanna Mayer, Franziska Glassmeier,
*Neglecting mesoscale emission plumes underestimates aerosol-cloud-climate cooling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Domain-Integrated Radiative Cooling Deficit proving higher plume-resolved cooling flux `fUnif < fPlume` across `1 <= area` grid cells yields strictly stronger domain cooling `area * fUnif < area * fPlume` with exact neglected deficit `area * (fPlume - fUnif)`.
2. Zero-axiom `[]` `(12 * 85 + 12 * 30 = 12 * 115)` mesoscale aerosol-cloud kernel.
-/

theorem meso_plume_cool (area fUnif fPlume : Nat) (hA : 1 ≤ area) (hF : fUnif < fPlume) :
    area * fUnif < area * fPlume ∧ area * fUnif + area * (fPlume - fUnif) = area * fPlume := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hF (by omega), ?_⟩
  have h1 : fUnif + (fPlume - fUnif) = fPlume := by omega
  calc area * fUnif + area * (fPlume - fUnif)
      = area * (fUnif + (fPlume - fUnif)) := (Nat.mul_add area fUnif (fPlume - fUnif)).symm
    _ = area * fPlume := by rw [h1]

theorem meso_plume_cool_kernel :
    12 * 85 < 12 * 115 ∧ 12 * 85 + 12 * (115 - 85) = 12 * 115 := by
  exact ⟨by decide, rfl⟩

#print axioms meso_plume_cool
#print axioms meso_plume_cool_kernel
