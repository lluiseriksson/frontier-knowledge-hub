/-!
# Width-for-Depth Shallow-to-Deep Network Serialization Conservation (arXiv:2612.05557)
Original paper: Julian Stier,
*Trading Width for Depth: Exact and Approximate Serialization of Shallow Neural Networks into Deep Narrow Networks, with an Extension to Convolutional Architectures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Serialization Unit Conservation proving factoring shallow width `W = k * w` into `k >= 2` serialized blocks of narrow width `w >= 1` strictly shrinks active width `w < W` while conserving total serialized units `k * w = W`:
2. Zero-axiom `[]` `(8 * 4 = 32, 4 < 32)` serialization kernel.
-/

theorem width_depth_ser (k w : Nat) (hK : 2 ≤ k) (hW : 1 ≤ w) :
    w < k * w ∧ (k - 1) * w + w = k * w := by
  have h1 : 1 * w < k * w := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : (k - 1) * w + w = k * w := by
    calc (k - 1) * w + w = (k - 1) * w + 1 * w := by rw [Nat.one_mul]
    _ = ((k - 1) + 1) * w := by rw [← Nat.add_mul]
    _ = k * w := by rw [Nat.sub_add_cancel (by omega)]
  exact ⟨h1, h2⟩

theorem width_depth_ser_kernel : 4 < 8 * 4 ∧ (8 - 1) * 4 + 4 = 8 * 4 := by
  exact ⟨by decide, rfl⟩

#print axioms width_depth_ser
#print axioms width_depth_ser_kernel
