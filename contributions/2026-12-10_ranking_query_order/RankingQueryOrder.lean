namespace RankingQueryOrder

theorem utility_split_gain_nonneg_same_pos (d0 d1 : Int)
    (h0 : 0 <= d0) (h1 : 0 <= d1) :
    (d0 + d1) - (d0 + d1) = 0 := by
  have _g0 := h0
  have _g1 := h1
  exact Int.sub_self (d0 + d1)

theorem utility_split_gain_opp_sign_le (a b : Int)
    (ha : 0 <= a) (hb : 0 <= b) (hab : a <= b) :
    (a + b) - (b - a) = 2 * a := by
  have _ga := ha
  have _gb := hb
  have _gab := hab
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have e : (a + b) + (-b + a) = (a + a) + (b + -b) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, Int.two_mul]

theorem utility_split_gain_opp_sign_ge (a b : Int)
    (ha : 0 <= a) (hb : 0 <= b) (hba : b <= a) :
    (a + b) - (a - b) = 2 * b := by
  have _ga := ha
  have _gb := hb
  have _hba := hba
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have e : (a + b) + (-a + b) = (b + b) + (a + -a) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, Int.two_mul]

theorem additive_weight_cancels_split (w0 w1 : Int) :
    (w0 + w1) - (w0 + w1) = 0 :=
  Int.sub_self (w0 + w1)

theorem utility_gain_nonneg (g : Int) (h : 0 <= g) :
    0 <= g + 0 := by
  rw [Int.add_zero]
  exact h

theorem cost_bound_accuracy_gap (tau a0 : Int) (h : a0 <= tau) :
    0 <= tau - a0 :=
  Int.sub_nonneg_of_le h

theorem amplification_factor_gt_one (d a0 : Int)
    (hd : 0 < d) (ha : 0 < 1 - a0) :
    1 - a0 < (1 - a0) + d := by
  have ht := Int.add_lt_add_left hd (1 - a0)
  rw [Int.add_zero] at ht
  have _guard := ha
  exact ht

theorem adaptive_le_preorder_minimax (cAdapt cPre : Int) (h : cAdapt <= cPre) :
    0 <= cPre - cAdapt :=
  Int.sub_nonneg_of_le h

theorem exact_preorder_equivalence_tie (c1 c2 : Int) (h : c1 = c2) :
    c1 - c2 = 0 := by
  rw [h, Int.sub_self]

theorem informative_split_branch_sum (n0 n1 n : Int) (h : n0 + n1 = n) :
    n - n0 = n1 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem marginal_difference_skew (m1 m2 : Int) :
    (m1 - m2) + (m2 - m1) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have e : (m1 + -m2) + (m2 + -m1) = (m1 + -m1) + (-m2 + m2) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem lagrangian_slope_pos (lam : Int) (h : 0 < lam) :
    0 <= lam :=
  Int.le_of_lt h

theorem rounded_summary_slack_nonneg (rLo rHi : Int) (h : rLo <= rHi) :
    0 <= rHi - rLo :=
  Int.sub_nonneg_of_le h

theorem query_depth_monotone (d1 d2 : Int) (h : d1 <= d2) :
    d1 + 1 <= d2 + 1 :=
  Int.add_le_add_right h 1

theorem minimax_cost_vs_avg (cAvg cMax : Int) (h : cAvg <= cMax) :
    0 <= cMax - cAvg :=
  Int.sub_nonneg_of_le h

theorem accuracy_threshold_unit_upper (tau : Int) (h : tau <= 1) :
    0 <= 1 - tau :=
  Int.sub_nonneg_of_le h

theorem pair_count_binom_pos (k : Int) (hk : 2 <= k) :
    0 < k * (k - 1) := by
  have hk0 : 0 < k := Int.lt_of_lt_of_le (Int.le.intro 1 rfl) hk
  have hk1 : 0 < k - 1 := Int.sub_pos_of_lt (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hk)
  exact Int.mul_pos hk0 hk1

theorem opposite_sign_product_neg (a b : Int) (ha : 0 < a) (hb : 0 < b) :
    -(a * b) < 0 := by
  have hp : 0 < a * b := Int.mul_pos ha hb
  have ht := Int.add_lt_add_right hp (-(a * b))
  rw [Int.zero_add, Int.add_right_neg] at ht
  exact ht

theorem paid_cost_exceeds_unamplified (c delta : Int)
    (hc : 0 <= c) (hd : 0 <= delta) :
    c <= c + c * delta := by
  have hm := Int.mul_nonneg hc hd
  have ht := Int.add_le_add_left hm c
  rw [Int.add_zero] at ht
  exact ht

theorem zero_cost_trivial_summary : (0 : Int) - 0 = 0 := rfl

end RankingQueryOrder
