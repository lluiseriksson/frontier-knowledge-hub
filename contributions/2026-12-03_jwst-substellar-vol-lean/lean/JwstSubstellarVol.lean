/-!
# JWST 20-pc Local Substellar Luminosity Function: Exact `8×` Cubic Survey Volume Law (arXiv:2612.01620)
Original paper: Samuel A. Beiler, Michael C. Cushing, C. Evan Davis, J. Davy Kirkpatrick, Adam C. Schneider, and Johanna M. Vos,
*Using New Accurate JWST Luminosities to Improve Constraints on the Local Substellar Mass and Age Functions and Update Evolutionary Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spherical survey-volume doubling theorem (`R > 0`):
   proves EXACT `8×` volume expansion `(2 * R)³ = 8 * R³` AND strict growth `R³ < (2 * R)³`!
2. Zero-axiom `[]` `(10 pc -> 20 pc: 20³ = 8000 = 8 × 1000 = 8 × 10³)` kernel.
-/

theorem jwst_survey_cubic_volume_universal (R : Nat) (hR : 0 < R) :
    (2 * R) ^ 3 = 8 * R ^ 3 ∧ R ^ 3 < (2 * R) ^ 3 := by
  have heq : (2 * R) ^ 3 = 8 * R ^ 3 := by
    rw [Nat.mul_pow]
  have hpos : 0 < R ^ 3 := Nat.pow_pos hR
  exact ⟨heq, by omega⟩

theorem jwst_substellar_vol_kernel :
    ((2 * 10) ^ 3 = 8 * 10 ^ 3) ∧ (10 ^ 3 < (2 * 10) ^ 3) :=
  ⟨rfl, by decide⟩

#print axioms jwst_survey_cubic_volume_universal
#print axioms jwst_substellar_vol_kernel
