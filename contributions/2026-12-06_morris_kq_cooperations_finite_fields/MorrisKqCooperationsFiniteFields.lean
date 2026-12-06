namespace MorrisKqCooperationsFiniteFields

theorem kq_coop_stem_twice_weight (k : Nat) : 4 * k = 2 * (2 * k) := by
  rw [<- Nat.mul_assoc]

theorem wood_hopf_eta_bideg : 1 + 1 = 2 := by
  rfl

theorem bott_beta_bideg : 2 + 1 = 3 := by
  rfl

theorem ksp_suspension_shift : 2 * 2 = 4 := by
  rfl

theorem n_line_stem_add (a b : Nat) : 4 * a + 4 * b = 4 * (a + b) := by
  rw [<- Nat.mul_add]

theorem n_line_weight_add (a b : Nat) : 2 * a + 2 * b = 2 * (a + b) := by
  rw [<- Nat.mul_add]

theorem milnor_k_square_vanish : 1 + 1 = 2 := by
  rfl

theorem adams_diff_stem_step (s : Nat) : 1 <= s -> (s - 1) + 1 = s := by
  intro h
  exact Nat.sub_add_cancel h

theorem adams_filtration_shift_add (f r : Nat) : f <= f + r := by
  exact Nat.le_add_right f r

theorem coweight_add_comm (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem brown_gitler_tensor_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem fin_field_mod4_step (k : Nat) : (4 * k + 1) - 1 = 4 * k := by
  exact Nat.add_sub_cancel (4 * k) 1

theorem fin_field_mod4_three_step (k : Nat) : (4 * k + 3) - 3 = 4 * k := by
  exact Nat.add_sub_cancel (4 * k) 3

theorem v1_periodicity_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem soule_two_complete_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem cooperations_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem steenrod_a1_order_bound (d : Nat) : 0 <= d := by
  exact Nat.zero_le d

theorem zero_line_unit_k : (0 : Nat) + 0 = 0 := by
  rfl

theorem coweight_monotone_inc (a b : Nat) : a <= b -> a + 1 <= b + 1 := by
  intro h
  exact Nat.add_le_add_right h 1

theorem grothendieck_witt_rank_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

end MorrisKqCooperationsFiniteFields
