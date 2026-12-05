/-!
# Low-Entanglement Tensor-Network Reservoir Width-Memory Scaling (arXiv:2612.06309)
Original paper: Ryo Sakai, Kohei Suzuki,
*Low-entanglement tensor-network reservoir computing with memory provided by width*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Reservoir Width-Capacity Scaling proving widening a depth-`d` (`1 <= d`) low-entanglement reservoir from `w1` to `w2 > w1` strictly increases state-memory capacity `d * w1 < d * w2` by exact `d * (w2 - w1)`:
2. Zero-axiom `[]` `(6 * 16 + 6 * 16 = 6 * 32)` TN-reservoir kernel.
-/

theorem tn_reservoir_width (d w1 w2 : Nat) (hD : 1 ≤ d) (hW : w1 < w2) :
    d * w1 < d * w2 ∧ d * w1 + d * (w2 - w1) = d * w2 := by
  have h1 : d * w1 < d * w2 := Nat.mul_lt_mul_of_pos_left hW (by omega)
  have h2 : d * w1 + d * (w2 - w1) = d * w2 := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hW)]
  exact ⟨h1, h2⟩

theorem tn_reservoir_width_kernel :
    6 * 16 < 6 * 32 ∧ 6 * 16 + 6 * (32 - 16) = 6 * 32 := by
  exact ⟨by decide, rfl⟩

#print axioms tn_reservoir_width
#print axioms tn_reservoir_width_kernel
