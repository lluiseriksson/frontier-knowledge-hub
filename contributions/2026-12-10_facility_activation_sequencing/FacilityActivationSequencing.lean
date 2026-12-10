namespace FacilityActivationSequencing

theorem min_sum_ratio_six_identity (b : Int) :
    (b + 1) * b - 6 * (b - 1) = (b - 2) * (b - 3) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one, Int.neg_add]
  have h6 : (6 : Int) = 2 + 3 + 1 := rfl
  have e1 : -(6 * b) = -(2 * b) + -(b * 3) + -b := by
    rw [h6, Int.add_mul, Int.add_mul, Int.one_mul, Int.neg_add, Int.neg_add, Int.mul_comm 3 b]
  have e : b * b + b + (-(6 * b) + 6) =
      b * b + -(2 * b) + (-(b * 3) + 2 * 3) + (b + -b) := by
    rw [e1, show (6 : Int) = 2 * 3 by rfl]
    ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem weierstrass_complement_sq_bound (z : Int) :
    (1 - z) * (1 + z) = 1 - z * z := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.one_mul, Int.mul_one]
  have e : 1 + -z + (z + -(z * z)) = 1 + -(z * z) + (z + -z) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem lp_prefix_chain_monotone (x1 x2 x3 : Int) (h1 : x1 <= x2) (h2 : x2 <= x3) :
    x1 <= x3 :=
  Int.le_trans h1 h2

theorem bucket_denom_pos (q : Int) (hq : 1 < q) :
    0 < q - 1 :=
  Int.sub_pos_of_lt hq

theorem load_bound_nonneg (b t : Int) (hb : 0 <= b) (ht : 0 <= t) :
    0 <= b * t :=
  Int.mul_nonneg hb ht

theorem processing_time_lower (t pj : Int) (h : pj <= t) :
    0 <= t - pj :=
  Int.sub_nonneg_of_le h

theorem lp_relaxation_lower_opt (lp opt : Int) (h : lp <= opt) :
    0 <= opt - lp :=
  Int.sub_nonneg_of_le h

theorem conversion_factor_ge_two (b : Int) (hb : 1 <= b) :
    2 <= b + 1 :=
  Int.add_le_add_right hb 1

theorem phase_capacity_slack (load cap : Int) (h : load <= cap) :
    0 <= cap - load :=
  Int.sub_nonneg_of_le h

theorem assignment_sum_partition (y1 y2 : Int) (h : y1 + y2 = 1) :
    1 - y1 = y2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem miss_prob_unit_bound (z : Int) (h1 : 0 <= z) (h2 : z <= 1) :
    0 <= 1 - z ∧ 1 - z <= 1 := by
  have lo : 0 <= 1 - z := Int.sub_nonneg_of_le h2
  have hi : 1 - z <= 1 := by
    have ht := Int.add_le_add_right h1 (1 - z)
    rw [Int.zero_add, Int.add_comm z (1 - z), Int.sub_add_cancel] at ht
    exact ht
  exact ⟨lo, hi⟩

theorem phase_round_ceiling_step (s1 s2 : Int) (h : s1 <= s2) :
    0 <= s2 - s1 :=
  Int.sub_nonneg_of_le h

theorem bucket_ratio_ge_two_double (q : Int) (hq : 2 <= q) :
    0 < q - 1 :=
  Int.sub_pos_of_lt (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hq)

theorem facility_activation_order (t1 t2 : Int) (h : t1 <= t2) :
    t1 + 0 <= t2 := by
  rw [Int.add_zero]
  exact h

theorem sum_weights_monotone (p1 p2 : Int) (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 + p2 :=
  Int.add_nonneg h1 h2

theorem beta_five_halves_beats_six : (35 : Nat) < 36 :=
  Nat.lt_succ_self 35

theorem covering_constraint_margin (u z : Int) (h : 1 <= u + z) :
    0 <= u + z - 1 :=
  Int.sub_nonneg_of_le h

theorem integral_time_dilation (d l : Int) (hd : 0 <= d) (hl : 0 <= l) :
    0 <= d * l :=
  Int.mul_nonneg hd hl

theorem tentative_to_final_scale (b eB : Int) (h1 : 0 <= b + 1) (h2 : 0 <= eB) :
    0 <= (b + 1) * eB :=
  Int.mul_nonneg h1 h2

theorem zero_activation_time : (0 : Int) * 1 = 0 := rfl

end FacilityActivationSequencing
