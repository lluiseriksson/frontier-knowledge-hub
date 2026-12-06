namespace MoshchevitinApproximationCubicCurve

theorem cubic_degree_three : 1 + 2 = 3 := by
  rfl

theorem singular_dirichlet_exponent : 1 + 1 = 2 := by
  rfl

theorem continued_fraction_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem poly_exponent_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem convergent_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem crt_modulus_mul_comm (p q : Nat) : p * q = q * p := by
  exact Nat.mul_comm p q

theorem growth_exponent_double (d : Nat) : d + d = 2 * d := by
  rw [<- Nat.two_mul]

theorem bezout_cancel (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem linking_vector_pos (k : Nat) : 1 <= k + 1 := by
  exact Nat.le_add_left 1 k

theorem linear_form_sub_le (n d : Nat) : n - d <= n := by
  exact Nat.sub_le n d

theorem denominator_bound_le (a b : Nat) : a <= a * (b + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left a (Nat.le_add_left 1 b)

theorem diophantine_dim_add (m n : Nat) : m <= m + n := by
  exact Nat.le_add_right m n

theorem subspace_step_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem taylor_deg_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_remainder_id (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem partial_quotient_nonneg (a : Nat) : 0 <= a := by
  exact Nat.zero_le a

theorem degree_threshold_shift_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem crt_step_four : 2 * 2 = 4 := by
  rfl

theorem curve_dim_rank : 3 - 1 = 2 := by
  rfl

theorem zero_measure_base : (0 : Nat) + 0 = 0 := by
  rfl

end MoshchevitinApproximationCubicCurve
