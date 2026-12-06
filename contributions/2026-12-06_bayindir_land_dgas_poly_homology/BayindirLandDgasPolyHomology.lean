namespace BayindirLandDgasPolyHomology

theorem formality_threshold_even_step (k : Nat) : (2 * k + 2) - 2 = 2 * k := by
  exact Nat.add_sub_cancel (2 * k) 2

theorem trunc_threshold_diff (p : Nat) : (2 * p + 2) - 2 = 2 * p := by
  exact Nat.add_sub_cancel (2 * p) 2

theorem root_adjunction_degree_bound (k l : Nat) : 1 <= k -> 1 <= l -> 1 <= k * l := by
  intro hk hl
  exact Nat.mul_pos hk hl

theorem koszul_dual_exterior_shift (n : Nat) : (n + 1) - 1 = n := by
  exact Nat.add_sub_cancel n 1

theorem coord_axes_witt_half (r : Nat) : 2 * r = r + r := by
  rw [Nat.two_mul]

theorem coord_axes_witt_cancel (r : Nat) : (r + r) - r = r := by
  exact Nat.add_sub_cancel r r

theorem s2_quotient_deg : 1 + 1 = 2 := by
  rfl

theorem hopkins_mahowald_cell_one : 0 + 1 = 1 := by
  rfl

theorem odd_cell_decomp_add (a b : Nat) : a + b = b + a := by
  exact Nat.add_comm a b

theorem postnikov_section_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := by
  exact Nat.add_assoc a b c

theorem dga_filtration_monotone (a b : Nat) : a <= b -> a + 2 <= b + 2 := by
  intro h
  exact Nat.add_le_add_right h 2

theorem big_witt_length_pos (r : Nat) : 1 <= r + 1 := by
  exact Nat.le_add_left 1 r

theorem milnor_square_mul_comm (a b : Nat) : a * b = b * a := by
  exact Nat.mul_comm a b

theorem exotic_enhancement_bound (k m : Nat) : k <= k * (m + 1) := by
  simpa [Nat.mul_one] using Nat.mul_le_mul_left k (Nat.le_add_left 1 m)

theorem prime_dg_field_shift (k : Nat) : (k + 1) - 1 = k := by
  exact Nat.add_sub_cancel k 1

theorem sphere_mod_p_exponent (s : Nat) : 3 <= s -> 1 <= s := by
  intro h
  exact Nat.le_trans (by decide : 1 <= 3) h

theorem centralizer_thh_zero_add (d : Nat) : d + 0 = d := by
  exact Nat.add_zero d

theorem mu_algebra_rank_le (l m : Nat) : l <= m -> l <= m + l := by
  intro h
  exact Nat.le_trans h (Nat.le_add_right m l)

theorem dwork_congruence_sub (x y : Nat) : x <= y -> x + (y - x) = y := by
  intro h
  exact Nat.add_sub_cancel' h

theorem burklund_ring_spectrum_step (a b : Nat) : a <= b -> a + a <= b + a := by
  intro h
  exact Nat.add_le_add_right h a

end BayindirLandDgasPolyHomology
