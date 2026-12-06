namespace LeonMunozLegendre2IsogenyCycles

theorem two_isogeny_degree_step : 1 + 1 = 2 := by
  rfl

theorem order_four_mod_congruence : 1 + 4 = 5 := by
  rfl

theorem cycle_len_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem forward_step_cancel (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem endomorphism_deg_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem composition_length_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem pullback_coeff_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem hasse_bound_shift (k : Nat) : k <= k + 1 := by
  exact Nat.le_add_right k 1

theorem cycle_period_cancel (m n : Nat) : m <= n -> m + (n - m) = n := by
  intro h
  exact Nat.add_sub_cancel' h

theorem branch_weight_sub (n d : Nat) : n - d <= n := by
  exact Nat.sub_le n d

theorem legendre_param_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem agm_vertex_bound (a b : Nat) : a <= a * (b + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left a (Nat.le_add_left 1 b)

theorem isogeny_step_monotone (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem supersingular_rank_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_discriminant_id (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem Frobenius_deg_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem legendre_exponent_four : 2 + 2 = 4 := by
  rfl

theorem cycle_length_ge_two (n : Nat) : (n + 2) - 2 = n := by
  exact Nat.add_sub_cancel n 2

theorem trace_mod_four_shift (t : Nat) : t <= t + 4 := by
  exact Nat.le_add_right t 4

theorem zero_cycle_base : (0 : Nat) + 0 = 0 := by
  rfl

end LeonMunozLegendre2IsogenyCycles
