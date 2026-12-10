namespace RingLoadingFiveFourths

theorem cut_identity_three_terms (x z1 z2 z3 : Int) :
    z1 - (z2 + z3) = 2 * (x + z1) - (x + (x + z1 + z2 + z3)) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add]
  rw [Int.two_mul x, Int.two_mul z1]
  simp only [Int.neg_add]
  have e : (x + x + (z1 + z1)) + (-x + (-x + -z1 + -z2 + -z3)) =
      (z1 + (-z2 + -z3)) + (x + -x) + (x + -x) + (z1 + -z1) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero, Int.add_zero]

theorem sheet_width_half_lower (d : Int) (hd0 : 0 <= d) (hd : 2 * d <= 1) :
    0 <= 1 - 2 * d ∧ 0 <= d :=
  ⟨Int.sub_nonneg_of_le hd, hd0⟩

theorem sheet_width_half_upper (d : Int) (h1 : 1 <= 2 * d) (hd1 : d <= 1) :
    2 * (1 - d) <= 1 := by
  rw [Int.mul_sub, Int.mul_one]
  have ht := Int.sub_le_sub_left h1 2
  rw [show (2 : Int) - 1 = 1 by rfl] at ht
  have _gd := hd1
  exact ht

theorem five_fourths_cleared_slack (l lStar d : Int) (h : 4 * l <= 4 * lStar + 5 * d) :
    0 <= (4 * lStar + 5 * d) - 4 * l :=
  Int.sub_nonneg_of_le h

theorem unit_demand_upper (u v : Int) (h : u + v <= 1) :
    0 <= 1 - (u + v) :=
  Int.sub_nonneg_of_le h

theorem demand_min_symmetric (d : Int) :
    d + (1 - d) = 1 := by
  rw [Int.add_comm, Int.sub_add_cancel]

theorem delta_le_half_cleared (del : Int) (h : 2 * del <= 1) :
    0 <= 1 - 2 * del :=
  Int.sub_nonneg_of_le h

theorem splice_step_gap_nonneg (wa wb : Int) (h : wa <= wb) :
    0 <= wb - wa :=
  Int.sub_nonneg_of_le h

theorem ring_arc_conservation (cw ccw tot : Int) (h : cw + ccw = tot) :
    tot - cw = ccw := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem skew_cyclic_rotation_step (z1 z2 : Int) :
    z1 + z2 = z2 + z1 :=
  Int.add_comm z1 z2

theorem single_pattern_load_bound (l x w : Int) (h : l <= x + w) :
    0 <= (x + w) - l :=
  Int.sub_nonneg_of_le h

theorem integer_rounding_parity_shift (k : Int) :
    (k + 1) - k = 1 := by
  rw [Int.add_comm, Int.add_sub_cancel]

theorem max_demand_nonneg (d : Int) (hd : 0 <= d) :
    0 <= 5 * d :=
  Int.mul_nonneg (Int.le.intro 5 rfl) hd

theorem unsplittable_ge_split (lStar l : Int) (h : lStar <= l) :
    0 <= l - lStar :=
  Int.sub_nonneg_of_le h

theorem five_fourths_exceeds_one : (4 : Nat) < 5 := Nat.lt_succ_self 4

theorem strip_width_unit : (2 : Int) * 1 - 1 = 1 := rfl

theorem sheet_pin_window (p l : Int) :
    (p - l) + l = p :=
  Int.sub_add_cancel p l

theorem ring_edge_count_ge_three (m : Int) (hm : 3 <= m) :
    0 < m :=
  Int.lt_of_lt_of_le (Int.le.intro 2 rfl) hm

theorem balanced_cut_four_nodes : (4 : Nat) * 1 = 4 := rfl

theorem zero_demand_zero_load : (0 : Int) * 5 = 0 := rfl

end RingLoadingFiveFourths
