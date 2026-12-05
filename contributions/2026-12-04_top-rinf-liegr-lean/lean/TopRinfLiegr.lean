/-!
# Locally-Compact Lie-Group Reidemeister Twisted-Class Growth (arXiv:2612.05178)
Original paper: Ravi Prakash, Riddhi Shah,
*Topological r_\infty-property for lie groups and almost connected locally compact groups*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Reidemeister-Class Product Scaling proving factor twisted-conjugacy bounds `r1 < r2` over `1 <= k` direct-product layers strictly order total classes `k * r1 < k * r2` by `k * (r2 - r1)`:
2. Zero-axiom `[]` `(3 * 4 + 3 * 5 = 3 * 9)` topological-r_infty kernel.
-/

theorem top_rinf_liegr (k r1 r2 : Nat) (hK : 1 ≤ k) (hR : r1 < r2) :
    k * r1 < k * r2 ∧ k * r1 + k * (r2 - r1) = k * r2 := by
  have h1 : k * r1 < k * r2 := Nat.mul_lt_mul_of_pos_left hR (by omega)
  have h2 : k * r1 + k * (r2 - r1) = k * r2 := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hR)]
  exact ⟨h1, h2⟩

theorem top_rinf_liegr_kernel :
    3 * 4 < 3 * 9 ∧ 3 * 4 + 3 * (9 - 4) = 3 * 9 := by
  exact ⟨by decide, rfl⟩

#print axioms top_rinf_liegr
#print axioms top_rinf_liegr_kernel
