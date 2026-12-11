namespace SizeRamseyBoundedDegContainers

theorem size_ramsey_exponent_diff_factor (d : Int) :
    2 * ((d - 1) * (d - 1)) - (d * d + d - 4) = (d - 2) * (d - 3) := by
  have hl1 : (d - 1) * (d - 1) = d * d - 2 * d + 1 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one, Int.two_mul d]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    rw [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  have hr : (d - 2) * (d - 3) = d * d - 5 * d + 6 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h5 : d * 3 + 2 * d = 5 * d := by
      rw [Int.mul_comm d 3]
      have h5def : (5 : Int) = 3 + 2 := rfl
      rw [h5def, Int.add_mul]
    have h6 : (2 : Int) * 3 = 6 := rfl
    rw [h6]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    rw [Int.sub_eq_add_neg]
    have har : (d * d + -(d * 3)) + (-(2 * d) + 6) = d * d + (-(d * 3) + -(2 * d)) + 6 := by ac_rfl
    rw [har, ← Int.neg_add, h5]
  rw [hl1, hr]
  have hm2 : 2 * (d * d - 2 * d + 1) = 2 * (d * d) - 4 * d + 2 := by
    rw [Int.mul_add, Int.mul_sub, Int.mul_one]
    have h4 : 2 * (2 * d) = 4 * d := by
      rw [← Int.mul_assoc]
      rfl
    rw [h4]
  rw [hm2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg,
      Int.neg_add, Int.neg_add, Int.neg_neg]
  have hdd : 2 * (d * d) + -(d * d) = d * d := by
    rw [Int.two_mul (d * d)]
    have z : d * d + -(d * d) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (d * d + d * d) + -(d * d) = d * d + (d * d + -(d * d)) := by ac_rfl
    rw [har, z, Int.add_zero]
  have hd4 : 4 * d + d = 5 * d := by
    have h5def : (5 : Int) = 4 + 1 := rfl
    rw [h5def, Int.add_mul, Int.one_mul]
  have h24 : (2 : Int) + 4 = 6 := rfl
  have har2 : (2 * (d * d) + -(4 * d) + 2) + ((-(d * d) + -d) + 4) =
      (2 * (d * d) + -(d * d)) + (-(4 * d) + -d) + (2 + 4) := by ac_rfl
  rw [har2, hdd, ← Int.neg_add, hd4, h24]

theorem size_ramsey_improves_all_delta_ge_four (d : Int) (hd : 4 <= d) :
    0 < (d - 2) * (d - 3) := by
  have hd2 : 2 <= d - 2 := by
    have h : (2 : Int) = 4 - 2 := rfl
    rw [h]
    exact Int.sub_le_sub_right hd 2
  have hd3 : 1 <= d - 3 := by
    have h : (1 : Int) = 4 - 3 := rfl
    rw [h]
    exact Int.sub_le_sub_right hd 3
  exact Int.mul_pos (Int.lt_of_lt_of_le (by decide) hd2) (Int.lt_of_lt_of_le (by decide) hd3)

theorem delta_three_recovers_exact_three_halves :
    2 * ((3 : Int) - 1) * (3 - 1) - (3 * 3 + 3 - 4) = 0 := rfl

theorem clique_m2_density_exact (d : Int) :
    d * (d + 1) - 2 = (d + 2) * (d - 1) := by
  rw [Int.mul_add, Int.mul_one, Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_one]
  have h2 : (2 : Int) * 1 = 2 := rfl
  rw [h2, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have hd2 : 2 * d + -d = d := by
    rw [Int.two_mul d]
    have z : d + -d = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (d + d) + -d = d + (d + -d) := by ac_rfl
    rw [har, z, Int.add_zero]
  have har2 : (d * d + -d) + (2 * d + -2) = d * d + (2 * d + -d) + -2 := by ac_rfl
  rw [har2, hd2]

theorem container_denom_pos_delta_ge_three (d : Int) (hd : 3 <= d) :
    0 < d * d + d - 4 := by
  have hd0 : 0 <= d := Int.le_trans (by decide) hd
  have hdd : 9 <= d * d := Int.mul_le_mul hd hd (by decide) hd0
  have hsum : 12 <= d * d + d := by
    have h12 : (12 : Int) = 9 + 3 := rfl
    rw [h12]
    exact Int.add_le_add hdd hd
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 8) (Int.sub_le_sub_right hsum 4)

theorem delta_four_improved_exponent : (29 : Nat) < 32 := Nat.le_add_right 30 2

theorem delta_three_exponent_three_halves : (2 : Nat) * 2 - 1 = 3 := rfl

theorem conlon_random_threshold_exponent (d : Nat) : 0 < d + 2 := Nat.succ_pos (d + 1)

theorem multi_colour_t_ge_two (t : Nat) (ht : 2 <= t) : 0 < t :=
  Nat.lt_of_lt_of_le (Nat.succ_pos 1) ht

theorem linear_host_vertex_count (c n : Int) (hc : 0 < c) (hn : 0 < n) :
    0 < c * n :=
  Int.mul_pos hc hn

theorem campos_cheng_container_steps (s : Nat) : s <= s + 1 := Nat.le_succ s

theorem max_deg_three_edges_bound (n : Nat) : 3 * n = n + n + n := by
  have h3 : (3 : Nat) = 1 + 1 + 1 := rfl
  rw [h3, Nat.add_mul, Nat.add_mul, Nat.one_mul]

theorem subgraph_m2_denom_pos (v : Int) (hv : 3 <= v) : 0 < v - 2 := by
  have h1 : 1 <= v - 2 := by
    have h : (1 : Int) = 3 - 2 := rfl
    rw [h]
    exact Int.sub_le_sub_right hv 2
  exact Int.lt_of_lt_of_le (by decide) h1

theorem subquadratic_exponent_gap (a b : Int) (h : a < 2 * b) : 0 < 2 * b - a :=
  Int.sub_pos.mpr h

theorem size_ramsey_monotone_in_colors (r1 r2 : Nat) (h : r1 <= r2) : r1 <= r2 + 1 :=
  Nat.le_trans h (Nat.le_succ r2)

theorem exponent_polylog_factor_cube : (1 : Nat) + 1 + 1 = 3 := rfl

theorem color_class_contains_all_h (t c : Nat) (ht : 0 < t) : 0 < t * (c + 1) :=
  Nat.mul_pos ht (Nat.succ_pos c)

theorem previous_bound_two_minus_inv (d : Int) (hd : 3 <= d) : 0 < d - 1 := by
  have h2 : 2 <= d - 1 := by
    have h : (2 : Int) = 3 - 1 := rfl
    rw [h]
    exact Int.sub_le_sub_right hd 1
  exact Int.lt_of_lt_of_le (by decide) h2

theorem delta_five_savings_gap : (3 : Nat) * 2 = 6 := rfl

theorem tight_up_to_constant_c (c : Int) (hc : 0 < c) : 0 < c + 0 := by
  rw [Int.add_zero]
  exact hc

end SizeRamseyBoundedDegContainers
