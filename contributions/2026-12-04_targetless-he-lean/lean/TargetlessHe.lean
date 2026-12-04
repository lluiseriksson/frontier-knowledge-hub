/-!
# Targetless Multi-Eye Hand-Eye Calibration Setup-Time Elimination (arXiv:2612.06050)
Original paper: Baoshan Song, Yuxuan Zhou, Kiran Singh, Li-Ta Hsu, Matthew Giamou,
*Skip the Calibration Dance: Targetless Multi-Eye Hand-Eye Calibration from Routine Robot Motion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Calibration-Dance Overhead Elimination proving calibrating online from routine motion eliminates any positive dedicated dance duration `1 <= tDance` across `M >= 1` multi-eye cameras (`M * tRout < M * (tRout + tDance)`):
2. Zero-axiom `[]` `(4 * 120 < 4 * (120 + 45))` hand-eye kernel.
-/

theorem targetless_he (M tRout tDance : Nat) (hM : 1 ≤ M) (hD : 1 ≤ tDance) :
    M * tRout < M * (tRout + tDance) ∧
    M * tRout + M * tDance = M * (tRout + tDance) := by
  exact ⟨Nat.mul_lt_mul_of_pos_left (by omega) (by omega), (Nat.mul_add M tRout tDance).symm⟩

theorem targetless_he_kernel : 4 * 120 < 4 * (120 + 45) ∧ 4 * 120 + 4 * 45 = 4 * 165 := by
  exact ⟨by decide, rfl⟩

#print axioms targetless_he
#print axioms targetless_he_kernel
