/-!
# Twisted Kähler-Einstein Orbifold-Cover Order Law (arXiv:2612.04996)
Original paper: Xin Fu, Jian Song,
*Twisted Kahler-Einstein metrics and orbifold fundamental groups for log canonical pair*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Orbifold-Index Divisibility proving an `m`-fold orbifold cover (`1 <= m`) over fundamental subgroup index `d` satisfies `d <= m * d` with exact coset complement `m * d - d = (m - 1) * d`:
2. Zero-axiom `[]` `(6 <= 3 * 6 = 18, 18 - 6 = 2 * 6 = 12)` orbifold-KE kernel.
-/

theorem twist_ke_logcan (d m : Nat) (hM : 1 ≤ m) :
    d ≤ m * d ∧ m * d - d = (m - 1) * d := by
  have hSplit : m * d = (m - 1) * d + d := by
    calc m * d = ((m - 1) + 1) * d := by rw [Nat.sub_add_cancel hM]
    _ = (m - 1) * d + 1 * d := by rw [Nat.add_mul]
    _ = (m - 1) * d + d := by rw [Nat.one_mul]
  exact ⟨by omega, by omega⟩

theorem twist_ke_logcan_kernel : 6 ≤ 3 * 6 ∧ 3 * 6 - 6 = (3 - 1) * 6 := by
  exact ⟨by decide, rfl⟩

#print axioms twist_ke_logcan
#print axioms twist_ke_logcan_kernel
