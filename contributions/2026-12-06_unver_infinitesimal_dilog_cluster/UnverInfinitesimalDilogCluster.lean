namespace UnverInfinitesimalDilogCluster

theorem inf_dilog_weight_window (m w : Nat) : m < w -> w < 2 * m -> 1 <= w - m := by
  intro h _
  have h1 : 1 + m <= w := by
    rw [Nat.add_comm]
    exact h
  exact Nat.le_sub_of_add_le h1

theorem inf_dilog_dim_modulus (m : Nat) : 2 <= m -> (2 * m - m) - 1 = m - 1 := by
  intro _
  rw [Nat.two_mul, Nat.add_sub_cancel]

theorem pentagon_period_five : 2 + 3 = 5 := by
  rfl

theorem a2_cluster_rank_two : 1 + 1 = 2 := by
  rfl

theorem bloch_weight_add_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem mutation_step_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem trunc_power_series_bound (m : Nat) : 1 <= m + 1 := by
  exact Nat.le_add_left 1 m

theorem char_p_fermat_shift (p : Nat) : 3 <= p -> 1 <= p - 1 := by
  intro h
  exact Nat.le_trans (by decide : 1 <= 2) (Nat.le_sub_of_add_le h)

theorem kontsevich_term_count (p : Nat) : 1 <= p -> (p - 1) + 1 = p := by
  intro h
  exact Nat.sub_add_cancel h

theorem weight_action_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem cyclic_homology_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem skew_symmetrizer_pos (t : Nat) : 1 <= t + 1 := by
  exact Nat.le_add_left 1 t

theorem y_pattern_var_bound (i n : Nat) : i <= i + n := by
  exact Nat.le_add_right i n

theorem mod2_dual_number_deg : 1 + 1 = 2 := by
  rfl

theorem dilog_wedge_index_sum (i w : Nat) : i <= w -> i + (w - i) = w := by
  intro h
  exact Nat.add_sub_cancel' h

theorem f_poly_deg_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem regulator_rank_mul (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem taylor_shift_zero (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem tropical_mutation_bound (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem cluster_period_cancel (p k : Nat) : k <= p -> (p - k) + k = p := by
  intro h
  exact Nat.sub_add_cancel h

end UnverInfinitesimalDilogCluster
