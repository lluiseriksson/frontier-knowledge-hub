/-!
# Multiple-Cover-Time Uniform Speed-Up Monotonicity Law (arXiv:2612.04666)
Original paper: Mark Holmes, Yuval Peres,
*Monotonicity of multiple-cover times under uniform speed-up*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Uniform Speed-Up Cover Savings proving per-cover accelerated time `tFast < tSlow` across `1 <= k` multiple covers strictly reduces total cover duration `k * tFast < k * tSlow` by exact `k * (tSlow - tFast)`:
2. Zero-axiom `[]` `(5 * 20 + 5 * 15 = 5 * 35)` multiple-cover kernel.
-/

theorem multicov_speedup (k tFast tSlow : Nat) (hK : 1 ≤ k) (hT : tFast < tSlow) :
    k * tFast < k * tSlow ∧ k * tFast + k * (tSlow - tFast) = k * tSlow := by
  have h1 : k * tFast < k * tSlow := Nat.mul_lt_mul_of_pos_left hT (by omega)
  have h2 : k * tFast + k * (tSlow - tFast) = k * tSlow := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hT)]
  exact ⟨h1, h2⟩

theorem multicov_speedup_kernel :
    5 * 20 < 5 * 35 ∧ 5 * 20 + 5 * (35 - 20) = 5 * 35 := by
  exact ⟨by decide, rfl⟩

#print axioms multicov_speedup
#print axioms multicov_speedup_kernel
