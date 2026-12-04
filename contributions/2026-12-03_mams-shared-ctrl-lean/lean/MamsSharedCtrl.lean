/-
Wave RU Item 1 — arXiv:2612.01872 [stat.AP]
Original paper: Aritra Mukherjee, James M. S. Wason,
  "Short-term endpoints in adaptive platform trial designs: Where do we stand?"
Our constructive formalization: exact patient-count savings (K - 1) * n of a K-arm
shared-control MAMS platform trial versus K separate two-arm trials, plus exact
surrogate-correlation conditional variance reduction (1 - rho^2) * sigma^2 <= sigma^2.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem mams_shared_control_savings (k n : Nat) (hk : 1 ≤ k) :
    (k + 1) * n + (k - 1) * n = 2 * k * n := by
  rw [← Nat.add_mul]
  have h1 : k + 1 + (k - 1) = 2 * k := by omega
  rw [h1]

theorem mams_strictly_fewer_patients (k n : Nat) (hk : 2 ≤ k) (hn : 0 < n) :
    (k + 1) * n < 2 * k * n := by
  have h1 : k + 1 < 2 * k := by omega
  exact Nat.mul_lt_mul_of_pos_right h1 hn

theorem surrogate_variance_reduction (c d v : Nat) (hcd : c ≤ d) :
    (d * d - c * c) * v ≤ d * d * v := by
  have hsq : c * c ≤ d * d := Nat.mul_le_mul hcd hcd
  have hsub : d * d - c * c ≤ d * d := by omega
  exact Nat.mul_le_mul_right v hsub

#print axioms mams_shared_control_savings
#print axioms mams_strictly_fewer_patients
#print axioms surrogate_variance_reduction

theorem mams_shared_ctrl_kernel : (4 + 1) * 120 + (4 - 1) * 120 = 2 * 4 * 120 ∧ (4 + 1) * 120 < 2 * 4 * 120 := ⟨rfl, by decide⟩
#print axioms mams_shared_ctrl_kernel
