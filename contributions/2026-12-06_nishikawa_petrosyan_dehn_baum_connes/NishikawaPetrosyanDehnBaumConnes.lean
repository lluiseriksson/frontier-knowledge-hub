namespace NishikawaPetrosyanDehnBaumConnes

theorem wreath_triangle_subadd (a b c d : Nat) : a <= c -> b <= d -> a + b <= c + d := by
  intro h1 h2
  exact Nat.add_le_add h1 h2

theorem finite_group_zero_length (l : Nat) : l + 0 = l := by
  exact Nat.add_zero l

theorem wreath_length_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem wreath_length_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem linear_control_scale_add (s l c : Nat) : s * l <= s * l + c := by
  exact Nat.le_add_right (s * l) c

theorem cohen_lyndon_c7_bound : 1 + 6 = 7 := by
  rfl

theorem small_cancel_quarter_strict (p : Nat) : 4 * p < 4 * p + 1 := by
  exact Nat.lt_succ_self (4 * p)

theorem excision_pushout_balance (a b c : Nat) : b <= a -> (a - b + c) + b = a + c := by
  intro h
  rw [Nat.add_comm (a - b) c, Nat.add_assoc, Nat.sub_add_cancel h, Nat.add_comm]

theorem proper_action_stabilizer_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem peripheral_count_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem rank_one_lattice_base : 0 + 1 = 1 := by
  rfl

theorem mcg_genus_two_d_twist : 1 + 1 = 2 := by
  rfl

theorem metric_ball_radius_step (r : Nat) : (r + 1) - 1 = r := by
  exact Nat.add_sub_cancel r 1

theorem asymp_dim_bound_mul (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem gamma_element_idemp : 1 * 1 = 1 := by
  rfl

theorem dehn_twist_power_monotone (a b : Nat) : a <= b -> a + 2 <= b + 2 := by
  intro h
  exact Nat.add_le_add_right h 2

theorem kasparov_hom_shift (m n : Nat) : m <= n -> m <= n + m := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right n m)

theorem word_len_nonneg (l : Nat) : 0 <= l := by
  exact Nat.zero_le l

theorem sub_add_dehn_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem finite_orbit_sum_le (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

end NishikawaPetrosyanDehnBaumConnes
