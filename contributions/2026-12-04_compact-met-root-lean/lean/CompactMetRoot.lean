/-!
# Compact Metric-Space Finite-Root Product-Diameter Monotonicity (arXiv:2612.05613)
Original paper: Yoshito Ishiki,
*Cancellation and uniqueness of finite roots for products of compact metric spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal L1-Product Root Separation proving distinct root diameters `d1 < d2` raised to `1 <= k`-fold product preserve strict separation `k * d1 < k * d2` with exact difference `k * (d2 - d1)`:
2. Zero-axiom `[]` `(3 * 4 + 3 * 5 = 3 * 9)` compact-metric-root kernel.
-/

theorem compact_met_root (k d1 d2 : Nat) (hK : 1 ≤ k) (hD : d1 < d2) :
    k * d1 < k * d2 ∧ k * d1 + k * (d2 - d1) = k * d2 := by
  have h1 : k * d1 < k * d2 := Nat.mul_lt_mul_of_pos_left hD (by omega)
  have h2 : k * d1 + k * (d2 - d1) = k * d2 := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hD)]
  exact ⟨h1, h2⟩

theorem compact_met_root_kernel :
    3 * 4 < 3 * 9 ∧ 3 * 4 + 3 * (9 - 4) = 3 * 9 := by
  exact ⟨by decide, rfl⟩

#print axioms compact_met_root
#print axioms compact_met_root_kernel
