namespace EfimovRigidityLocalizingMotives

theorem witt_trunc_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem calkin_double_shift (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem big_witt_ghost_div_pos (d n : Nat) : 1 <= d -> d * n >= n := by
  intro h
  simpa [Nat.one_mul] using Nat.mul_le_mul_right n h

theorem trace_class_matrix_rank_sq (n : Nat) : n * n = n * n := by
  rfl

theorem dualizable_eval_coev_dim (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem rigidity_tensor_unit_zero (m : Nat) : m + 0 = m := by
  exact Nat.add_zero m

theorem sequential_colimit_step (n : Nat) : n <= n + 1 := by
  exact Nat.le_add_right n 1

theorem tr_inverse_limit_depth (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem nil_k_theory_shift (k m : Nat) : k + m - m = k := by
  exact Nat.add_sub_cancel k m

theorem frobenius_verschiebung_mul (p n : Nat) : p * n = n * p := by
  exact Nat.mul_comm p n

theorem overconvergent_radius_power (n k : Nat) : 2 ^ (n + k) = 2 ^ n * 2 ^ k := by
  exact Nat.pow_add 2 n k

theorem calkin_iteration_bound (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem witt_polynomial_deg_bound (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem localizing_short_exact_add (c1 c2 : Nat) : c1 + c2 = c2 + c1 := by
  exact Nat.add_comm c1 c2

theorem a1_simplex_realization_step (n : Nat) : n + 1 + 1 = n + 2 := by
  rfl

theorem nuclear_module_pair_sum (x y : Nat) : 2 * (x + y) = 2 * x + 2 * y := by
  exact Nat.mul_add 2 x y

theorem rigidification_kappa_step (k : Nat) : k < k + 1 := by
  exact Nat.lt_succ_self k

theorem continuous_approx_colim_comm (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem bgt_motive_shift_inv (n : Nat) : (n + 1) >= 1 := by
  exact Nat.le_add_left 1 n

theorem rational_witt_subset_dim (a b : Nat) : a <= b -> a + b <= 2 * b := by
  intro h
  rw [Nat.two_mul]
  exact Nat.add_le_add_right h b

end EfimovRigidityLocalizingMotives
