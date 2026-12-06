namespace BuiEvansLesterPrattCentralLSigns

theorem weight_two_newform : 1 + 1 = 2 := by
  rfl

theorem holder_exponent_four : 2 * 2 = 4 := by
  rfl

theorem mollifier_interval_shift (j : Nat) : (j + 1) - 1 = j := by
  exact Nat.add_sub_cancel j 1

theorem root_number_sign_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem moment_sum_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem satake_deg_double (k : Nat) : k + k = 2 * k := by
  rw [<- Nat.two_mul]

theorem dirichlet_sub_cancel (a b : Nat) : a <= b -> a + (b - a) = b := by
  intro h
  exact Nat.add_sub_cancel' h

theorem conductor_bound_pos (q : Nat) : 1 <= q + 1 := by
  exact Nat.le_add_left 1 q

theorem character_count_le (s q : Nat) : s <= s + q := by
  exact Nat.le_add_right s q

theorem prime_power_div_le (n d : Nat) : n - d <= n := by
  exact Nat.sub_le n d

theorem euler_factor_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem dirichlet_poly_len_le (l k : Nat) : l <= l * (k + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left l (Nat.le_add_left 1 k)

theorem sign_proportion_step (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem mollifier_length_trans (a b : Nat) : a <= b -> a <= b + a := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right b a)

theorem zero_vanishing_add (k : Nat) : k + 0 = k := by
  exact Nat.add_zero k

theorem positive_twist_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem functional_eq_shift_two (k : Nat) : (k + 2) - 2 = k := by
  exact Nat.add_sub_cancel k 2

theorem hecke_sym_square_deg : 1 + 2 = 3 := by
  rfl

theorem prime_conductor_add_step (q : Nat) : q <= q + 2 := by
  exact Nat.le_add_right q 2

theorem zero_moment_base : (0 : Nat) + 0 = 0 := by
  rfl

end BuiEvansLesterPrattCentralLSigns
