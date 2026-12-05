/-!
# Weight-Tied vs Untied ResNet Extra-Euler-Step Parameter Savings (arXiv:2612.06303)
Original paper: Jaume Ivars Grimalt,
*What Extra Euler Steps Reveal About Residual Networks: Feature Dynamics in Weight-Tied and Untied Stages*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Weight-Tied Euler-Stage Savings proving unrolling a weight-tied residual block (`1 <= p`) across `L >= 2` Euler steps strictly uses fewer parameters than an untied stage `p < L * p`, saving exact `(L - 1) * p`:
2. Zero-axiom `[]` `(500 + 7 * 500 = 8 * 500)` Euler-ResNet kernel.
-/

theorem euler_resnet_dy (L p : Nat) (hL : 2 ≤ L) (hP : 1 ≤ p) :
    p < L * p ∧ p + (L - 1) * p = L * p := by
  have h1 : 1 * p < L * p := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : p + (L - 1) * p = L * p := by
    calc p + (L - 1) * p = 1 * p + (L - 1) * p := by rw [Nat.one_mul]
    _ = (1 + (L - 1)) * p := by rw [← Nat.add_mul]
    _ = L * p := by rw [Nat.add_comm 1 (L - 1), Nat.sub_add_cancel (by omega)]
  exact ⟨h1, h2⟩

theorem euler_resnet_dy_kernel : 500 < 8 * 500 ∧ 500 + (8 - 1) * 500 = 8 * 500 := by
  exact ⟨by decide, rfl⟩

#print axioms euler_resnet_dy
#print axioms euler_resnet_dy_kernel
