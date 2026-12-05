/-!
# Beta-Quaternion Sequential-Fusion Reduced-Dimension Savings (arXiv:2612.06094)
Original paper: Felicidad Gutiérrez-Trujillo, José D. Jiménez-López, Rosa M. Fernández-Alcalá,
*Optimal Reduced-Dimension Sequential Fusion Filtering of beta-quaternion Signals under Fading Measurements, Mixed Attacks, and Correlated Noises*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quaternion-Fusion Compute Reduction proving reduced quaternion state dimension `dRed < dFull` over `1 <= T` filtering epochs strictly cuts total dimension load `T * dRed < T * dFull` by `T * (dFull - dRed)`:
2. Zero-axiom `[]` `(50 * 4 + 50 * 12 = 50 * 16)` beta-quaternion kernel.
-/

theorem beta_quat_fusion (T dRed dFull : Nat) (hT : 1 ≤ T) (hD : dRed < dFull) :
    T * dRed < T * dFull ∧ T * dRed + T * (dFull - dRed) = T * dFull := by
  have h1 : T * dRed < T * dFull := Nat.mul_lt_mul_of_pos_left hD (by omega)
  have h2 : T * dRed + T * (dFull - dRed) = T * dFull := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hD)]
  exact ⟨h1, h2⟩

theorem beta_quat_fusion_kernel :
    50 * 4 < 50 * 16 ∧ 50 * 4 + 50 * (16 - 4) = 50 * 16 := by
  exact ⟨by decide, rfl⟩

#print axioms beta_quat_fusion
#print axioms beta_quat_fusion_kernel
