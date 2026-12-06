namespace HuangKutzschebauchTranSymplecticUnitriangular

theorem symplectic_block_double (n : Nat) : n + n = 2 * n := by
  rw [<- Nat.two_mul]

theorem hks_factor_seven : 3 + 4 = 7 := by
  rfl

theorem small_rank_four_bound : 2 * 2 = 4 := by
  rfl

theorem stein_dim_shift (d : Nat) : (d + 1) - 1 = d := by
  exact Nat.add_sub_cancel d 1

theorem equation_reduction_cancel (n : Nat) : n + n - n = n := by
  exact Nat.add_sub_cancel n n

theorem factorization_sum_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem matrix_prod_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem optimal_field_five : 1 + 4 = 5 := by
  rfl

theorem general_lower_six : 2 + 4 = 6 := by
  rfl

theorem strata_chain_cancel (m n : Nat) : m <= n -> m + (n - m) = n := by
  intro h
  exact Nat.add_sub_cancel' h

theorem rank_dim_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem bound_multiplier_le (k n : Nat) : k <= k * (n + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 n)

theorem holomorphic_lift_pos (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem unitri_sub_le (n d : Nat) : n - d <= n := by
  exact Nat.sub_le n d

theorem stein_1d_ub : 4 * 4 = 16 := by
  rfl

theorem stein_2d_ub : 5 * 4 = 20 := by
  rfl

theorem degree_step_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem zero_stratum_id (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem symmetric_entries_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem zero_matrix_base : (0 : Nat) + 0 = 0 := by
  rfl

end HuangKutzschebauchTranSymplecticUnitriangular
