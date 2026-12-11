namespace ExactTverbergCaratheodory

theorem tverberg_radon_special_case (d : Int) :
    (2 - 1) * (d + 1) + 1 = d + 2 := by
  have h21 : (2 : Int) - 1 = 1 := rfl
  rw [h21, Int.one_mul, Int.add_assoc]
  rfl

theorem tverberg_threshold_at_r3_d2 : (3 - 1) * (2 + 1) + 1 = (7 : Nat) := rfl

theorem tr3_tr7_dimension_identity (d r : Int) :
    (r - 2) * ((r - 1) * (d + 1) + 1) - 1 =
      (r - 1) * (d + 1) + ((r - 1) * (d + 1) + 1) * (r - 3) := by
  have hr : r - 2 = (r - 3) + 1 := by
    repeat rw [Int.sub_eq_add_neg]
    have h23 : (-3 : Int) + 1 = -2 := rfl
    rw [Int.add_assoc r (-3) 1, h23]
  rw [hr, Int.add_mul, Int.one_mul, Int.mul_comm (r - 3) ((r - 1) * (d + 1) + 1)]
  repeat rw [Int.sub_eq_add_neg]
  have z : 1 + (-1 : Int) = 0 := rfl
  have har : ((r + -1) * (d + 1) + 1) * (r + -3) + ((r + -1) * (d + 1) + 1) + -1 =
      ((r + -1) * (d + 1) + ((r + -1) * (d + 1) + 1) * (r + -3)) + (1 + (-1 : Int)) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem simplex_lift_three_sum_zero (e1 e2 : Int) :
    e1 + e2 + (-(e1 + e2)) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem tr1_decode_t1_u0_coord (a1 a2 : Int) :
    (a1 - a2) + (a1 + a2) = 2 * a1 := by
  rw [Int.sub_eq_add_neg]
  have z : -a2 + a2 = 0 := by rw [Int.add_comm (-a2), ← Int.sub_eq_add_neg, Int.sub_self]
  have har : (a1 + -a2) + (a1 + a2) = (a1 + a1) + (-a2 + a2) := by ac_rfl
  rw [har, z, Int.add_zero, Int.two_mul]

theorem tr1_decode_t2_u0_coord (a1 a2 : Int) :
    (a2 - a1) + (a1 + a2) = 2 * a2 := by
  rw [Int.sub_eq_add_neg]
  have z : -a1 + a1 = 0 := by rw [Int.add_comm (-a1), ← Int.sub_eq_add_neg, Int.sub_self]
  have har : (a2 + -a1) + (a1 + a2) = (a2 + a2) + (-a1 + a1) := by ac_rfl
  rw [har, z, Int.add_zero, Int.two_mul]

theorem tr1_decode_t1_u0_height (m : Int) :
    -(m - 2) + (m - 2) = 0 := by
  rw [Int.add_comm (-(m - 2)), ← Int.sub_eq_add_neg, Int.sub_self]

theorem tr1_decode_t3_uk_height (m : Int) :
    2 * (m - 2) + 2 * (m - 2) * (-1) = 0 := by
  have hm : 2 * (m - 2) * (-1) = -(2 * (m - 2)) := by
    rw [Int.mul_comm (2 * (m - 2)) (-1), Int.neg_mul, Int.one_mul]
  rw [hm, ← Int.sub_eq_add_neg, Int.sub_self]

theorem tr1_decode_t3_uk_coord (l ak : Int) :
    2 * l * ak + 0 = (2 * l) * ak := by
  rw [Int.add_zero]

theorem tr8_simplex_weight_sum (r w1 w2 : Int) (hw : r * (w1 + w2) = 1) :
    r * w1 + r * w2 = 1 := by
  rw [← Int.mul_add]
  exact hw

theorem tr8_tverberg_point_scaling (r w1 w2 p1 p2 : Int) :
    (r * w1) * p1 + (r * w2) * p2 = r * (w1 * p1 + w2 * p2) := by
  rw [Int.mul_add, Int.mul_assoc, Int.mul_assoc]

theorem flow_balance_sigma_identity (o i : Int) :
    o - i = -(i - o) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem flow_conservation_total_two (o1 o2 i1 i2 : Int) :
    (o1 - i1) + (o2 - i2) = (o1 + o2) - (i1 + i2) := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add]
  ac_rfl

theorem radon_convex_equal_zero (c1 c2 : Int) (h : c1 = c2) : c1 - c2 = 0 := by
  rw [h, Int.sub_self]

theorem excess_colors_positive (d : Int) (hd : 0 <= d) :
    0 < 6 * (d + 1) := by
  have hd1 : 0 < d + 1 := Int.lt_of_lt_of_le (by decide) (Int.le_add_of_nonneg_left hd)
  exact Int.mul_pos (by decide) hd1

theorem failure_prob_four_trials : (4 : Nat) * 4 * 4 * 4 = 256 := rfl

theorem monte_carlo_j4_beats_hundred : (100 : Nat) < 256 :=
  Nat.le_add_right 101 155

theorem nonnegative_dependence_preserves_nonzero (w1 w2 : Int)
    (h1 : 0 <= w1) (h2 : 0 < w2) : 0 < w1 + w2 := by
  have hz : 0 <= w1 := h1
  have hl : w2 <= w1 + w2 := Int.le_add_of_nonneg_left hz
  exact Int.lt_of_lt_of_le h2 hl

theorem threshold_strict_above_two_parts (d r : Int) (hd : 0 <= d) (hr : 2 <= r) :
    2 <= (r - 1) * (d + 1) + 1 := by
  have hr1 : 1 <= r - 1 := by
    have h21 : (2 : Int) - 1 = 1 := rfl
    have hs : (2 : Int) - 1 <= r - 1 := Int.sub_le_sub_right hr 1
    rw [h21] at hs
    exact hs
  have hd1 : 1 <= d + 1 := by
    rw [Int.add_comm d 1]
    exact Int.le_add_of_nonneg_right hd
  have hprod : 1 <= (r - 1) * (d + 1) := by
    have hm := Int.mul_le_mul hr1 hd1 (by decide) (Int.le_trans (by decide) hr1)
    rw [Int.one_mul] at hm
    exact hm
  have hadd := Int.add_le_add_right hprod 1
  exact hadd

theorem las_vegas_expected_trials_le_two : (4 : Nat) < 2 * 3 :=
  Nat.le_add_right 5 1

end ExactTverbergCaratheodory
