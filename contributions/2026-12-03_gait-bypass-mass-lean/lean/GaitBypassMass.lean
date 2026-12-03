/-!
# Transfemoral Amputee Gait Inverse Dynamics: Bypass-Socket Mass-Torque Bias (arXiv:2612.03997)
Original paper: Saar Nitecki, Elad Siman Tov, Maria Dahmosh, and Nili E. Krausz,
*De-Bypassing Inverse Dynamics for Transfemoral Amputee Gait Prediction: A Pilot Study*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bypass-socket added-mass joint-moment theorem (`m, mb, a, L > 0`):
   proves EXACT linear decomposition `(m + mb) * a * L = m * a * L + mb * a * L` AND strict
   overestimation `m * a * L < (m + mb) * a * L` requiring de-bypassing subtraction!
2. Zero-axiom `[]` `(m = 4, mb = 2, a = 5, L = 3 -> true 60 < bypass 90 = 60 + 30)` kernel.
-/

theorem gait_bypass_mass_torque_bias_universal (m mb a L : Nat)
    (_hm : 0 < m) (hmb : 0 < mb) (ha : 0 < a) (hL : 0 < L) :
    (m + mb) * a * L = m * a * L + mb * a * L ∧
    m * a * L < (m + mb) * a * L := by
  have heq : (m + mb) * a * L = m * a * L + mb * a * L := by
    rw [Nat.add_mul, Nat.add_mul]
  have hpos : 0 < mb * a * L := Nat.mul_pos (Nat.mul_pos hmb ha) hL
  exact ⟨heq, by omega⟩

theorem gait_bypass_mass_kernel :
    ((4 + 2) * 5 * 3 = 4 * 5 * 3 + 2 * 5 * 3) ∧ (60 < 90) :=
  ⟨rfl, by decide⟩

#print axioms gait_bypass_mass_torque_bias_universal
#print axioms gait_bypass_mass_kernel
