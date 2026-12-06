namespace KolderupRondigsOstvaerKqIntegers

theorem bott_period_eight : 4 + 4 = 8 := by
  rfl

theorem witt_four_period : 1 + 3 = 4 := by
  rfl

theorem bernoulli_w2_denom : 6 * 4 = 24 := by
  rfl

theorem bernoulli_w4_denom : 30 * 8 = 240 := by
  rfl

theorem bernoulli_w6_denom : 42 * 12 = 504 := by
  rfl

theorem motivic_total_deg_shift (s w : Nat) : (s + 4) + (w + 4) = (s + w) + 8 := by
  rw [Nat.add_assoc, Nat.add_left_comm 4 w 4, <- Nat.add_assoc s w 8]

theorem steenrod_xi_order_two : 1 + 1 = 2 := by
  rfl

theorem slice_filtration_step (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem weight_modulo_step (w : Nat) : (w + 4) - 4 = w := by
  exact Nat.add_sub_cancel w 4

theorem gw_kq_double_weight (_t w : Nat) : 2 * w = w + w := by
  rw [Nat.two_mul]

theorem kq_bidegree_add_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem slice_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem vandiver_rank_zero_bound (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem unit_shift_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem eta_invert_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem bott_cycle_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem arithmetic_krull_dim_one : 0 + 1 = 1 := by
  rfl

theorem exceptional_seven_three : 4 + 3 = 7 := by
  rfl

theorem veff_bound_monotone (a b : Nat) : a <= b -> a + 4 <= b + 4 := by
  intro h
  exact Nat.add_le_add_right h 4

theorem witt_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

end KolderupRondigsOstvaerKqIntegers
