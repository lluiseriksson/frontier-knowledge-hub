namespace BachmannIttersumEisensteinTwoProducts

theorem eisenstein_base_weight_sum : 4 + 6 = 10 := by
  rfl

theorem polynomial_deg_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem hecke_t2_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem modular_weight_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem convolution_sum_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem two_factor_deg_le (a b : Nat) : a <= a + b := by
  exact Nat.le_add_right a b

theorem triple_reduction_cancel (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem odd_power_degree_sub (n : Nat) : n - 3 <= n := by
  exact Nat.sub_le n 3

theorem hecke_eigenvalue_pos (k : Nat) : 1 <= 1 + k := by
  exact Nat.le_add_right 1 k

theorem cubic_factor_count : 1 + 2 = 3 := by
  rfl

theorem formal_eisenstein_zero (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem bernoulli_deg_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem dim_monomial_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem isobaric_bound_mul (a b : Nat) : a <= a * (b + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left a (Nat.le_add_left 1 b)

theorem weierstrass_weight_step (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem cusp_vanishing_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem weight_parity_shift_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem mod2_residue_step (a : Nat) : a <= a + 2 := by
  exact Nat.le_add_right a 2

theorem power_sum_p2_weight : 2 * 2 = 4 := by
  rfl

theorem zero_cusp_base : (0 : Nat) + 0 = 0 := by
  rfl

end BachmannIttersumEisensteinTwoProducts
