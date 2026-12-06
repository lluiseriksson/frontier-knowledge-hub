namespace LandimKMotivesWeightsStacks

theorem weight_interval_length_add (a w : Nat) : (a + w) - a = w := by
  exact Nat.add_sub_cancel_left a w

theorem weight_shift_monotone (b c k : Nat) : b <= c -> b + k <= c + k := by
  intro h
  exact Nat.add_le_add_right h k

theorem heart_zero_width : (0 : Nat) + 0 = 0 := by
  rfl

theorem bott_periodicity_two_one : 2 * 1 = 2 := by
  rfl

theorem bott_shift_cancel (p q : Nat) : (p + q) - q = p := by
  exact Nat.add_sub_cancel p q

theorem cdh_excision_square_vertices : 2 * 2 = 4 := by
  rfl

theorem weight_exact_heart_preserve (n : Nat) : n <= n + 0 := by
  rw [Nat.add_zero]
  exact Nat.le_refl n

theorem stack_quotient_dim_diff (d g : Nat) : g <= d -> (d - g) + g = d := by
  intro h
  exact Nat.sub_add_cancel h

theorem levi_parabolic_strata_add (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem double_coset_sum_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem springer_gm_shift_pos (n : Nat) : 1 <= n + 1 := by
  exact Nat.le_add_left 1 n

theorem tame_group_stabilizer_mul (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem resolution_birational_deg_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem nilpotent_cone_weight_bound (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem reduced_motive_zero_add (r : Nat) : r + 0 = r := by
  exact Nat.add_zero r

theorem weyl_order_double_le (w : Nat) : w <= w + w := by
  exact Nat.le_add_right w w

theorem ind_res_adjunction_step (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem projective_pullback_bound (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

theorem connective_k_spectrum_nonneg (k : Nat) : 0 <= k := by
  exact Nat.zero_le k

theorem hyperbolic_loc_sub_cancel (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

end LandimKMotivesWeightsStacks
