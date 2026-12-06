namespace HofmannNicholsonSwanModulesStabilisation

theorem quat_q56_order_factor : 8 * 7 = 56 := by
  rfl

theorem plotnick_mod8_step : 4 + 8 = 12 := by
  rfl

theorem double_stabilisation_copies : 1 + 1 = 2 := by
  rfl

theorem wall_finiteness_shift (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem swan_ideal_sum_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem resolution_period_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem pullback_index_le (n k : Nat) : n - k <= n := by
  exact Nat.sub_le n k

theorem unit_group_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem stably_free_cancel (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem cw_dimension_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem free_rank_monotone (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem swan_map_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem group_order_mult_bound (g k : Nat) : g <= g * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left g (Nat.le_add_left 1 k)

theorem periodic_cohom_step (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem augmentation_rank_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_euler_inv (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem projective_rank_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem homotopy_equiv_shift_two (n : Nat) : (n + 2) - 2 = n := by
  exact Nat.add_sub_cancel n 2

theorem dim_three_mod_four : 1 + 2 = 3 := by
  rfl

theorem zero_obstruction_base : (0 : Nat) + 0 = 0 := by
  rfl

end HofmannNicholsonSwanModulesStabilisation
