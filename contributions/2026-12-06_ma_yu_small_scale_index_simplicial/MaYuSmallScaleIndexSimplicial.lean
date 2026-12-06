namespace MaYuSmallScaleIndexSimplicial

theorem ahat_deg0_unit : 1 + 0 = 1 := by
  rfl

theorem ahat_first_denom : 4 * 6 = 24 := by
  rfl

theorem ahat_second_factor : 4 * 1440 = 5760 := by
  rfl

theorem scalar_bound_degree_sub (m i : Nat) : m - i <= m := by
  exact Nat.sub_le m i

theorem simplex_exponent_pos (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem rescaling_dim_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem poincare_dual_cancel (m i : Nat) : i <= m -> i + (m - i) = m := by
  intro h
  exact Nat.add_sub_cancel' h

theorem epsilon_homology_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem universal_cover_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem coboundary_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem injectivity_scale_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem volume_bound_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem propagator_volume_le (v w : Nat) : v <= v * (w + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left v (Nat.le_add_left 1 w)

theorem isoperimetric_dim_le (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem vanishing_index_zero (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem simplicial_norm_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem cheeger_dim_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem suspension_arg_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem spin_degree_step : 2 + 2 = 4 := by
  rfl

theorem zero_propagation_base : (0 : Nat) + 0 = 0 := by
  rfl

end MaYuSmallScaleIndexSimplicial
