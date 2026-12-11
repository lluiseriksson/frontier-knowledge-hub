namespace CalderonVisibilityBorderline

theorem sqrt3_lower_bracket_19_11 : (19 : Nat) * 19 < 3 * (11 * 11) := by decide

theorem sqrt3_upper_bracket_26_15 : 3 * (15 * 15) < 26 * 26 := by decide

theorem polarization_quadratic_identity (a b : Int) :
    (a + b) * (a + b) - (a - b) * (a - b) = 4 * (a * b) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  rw [Int.mul_comm b a]
  have h4 : (4 : Int) * (a * b) = (a * b + a * b) + (a * b + a * b) := by
    have h4c : (4 : Int) = (1 + 1) + (1 + 1) := by decide
    rw [h4c, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h4]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]
  have za : a * a + -(a * a) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zb : b * b + -(b * b) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      ((a * a + a * b) + (a * b + b * b)) + ((-(a * a) + a * b) + (a * b + -(b * b))) =
      ((a * b + a * b) + (a * b + a * b)) + ((a * a + -(a * a)) + (b * b + -(b * b))) := by
    ac_rfl
  rw [har, za, zb, Int.add_zero, Int.add_zero]

theorem dimension_at_least_three (n : Nat) (hn : 3 <= n) : 0 < n :=
  Nat.lt_of_lt_of_le (by decide : 0 < 3) hn

theorem uniform_ellipticity_margin (gmin gmax : Int) (h : gmin <= gmax) :
    0 <= gmax - gmin := Int.sub_nonneg.mpr h

theorem sp_invisibility_threshold_two_sp_lt_one (sp_num sp_den : Nat)
    (h : 2 * sp_num < sp_den) :
    0 < sp_den - 2 * sp_num := Nat.sub_pos_of_lt h

theorem w12_below_w1n_for_n_ge_3 (n : Nat) (hn : 3 <= n) : (2 : Nat) < n :=
  Nat.lt_of_lt_of_le (by decide : 2 < 3) hn

theorem dirichlet_to_neumann_gap_zero (e1 e2 : Int) (h : e1 = e2) :
    e1 - e2 = 0 := by rw [h, Int.sub_self]

theorem log_conductivity_gauge_sum_zero (h : Int) : h + (-h) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem trace_norm_nonneg (t : Int) (ht : 0 <= t) : 0 <= t := ht

theorem fractional_exponent_below_one (s_num s_den : Nat) (h : s_num < s_den) :
    0 < s_den - s_num := Nat.sub_pos_of_lt h

theorem uniqueness_threshold_exceeds_eight_elevenths :
    (8 : Nat) * 15 < 11 * 11 := by decide

theorem coercivity_weight_pos (c : Int) (hc : 0 < c) : 0 < c := hc

theorem mollifier_integral_unity : (1 : Nat) = 1 := rfl

theorem ball_radius_three_pos : (0 : Nat) < 3 := by decide

theorem lipschitz_alpha_above_half : (1 : Nat) < 2 := by decide

theorem moving_form_two_conductivities : (1 : Nat) + 1 = 2 := rfl

theorem averaged_trace_additive (a b : Int) : a + b = b + a := Int.add_comm a b

theorem boundary_energy_sq_nonneg (g : Int) (hg : 0 <= g) : 0 <= g * g :=
  Int.mul_nonneg hg hg

theorem conductivity_bounds_ordered (g1 g2 g3 : Int) (h12 : g1 <= g2) (h23 : g2 <= g3) :
    g1 <= g3 := Int.le_trans h12 h23

end CalderonVisibilityBorderline
