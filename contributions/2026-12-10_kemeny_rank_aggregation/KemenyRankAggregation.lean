namespace KemenyRankAggregation

theorem utility_distance_duality (u d maxU : Int) (h : u + d = maxU) :
    maxU - d = u := by
  rw [← h, Int.add_sub_cancel]

theorem non_coalition_plus_coalition_cap (ws maxU : Int) :
    (1 - ws) * maxU + (ws * maxU - 1) = maxU - 1 := by
  rw [Int.sub_mul, Int.one_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have e : maxU + -(ws * maxU) + (ws * maxU + -1) = (maxU + -1) + (ws * maxU + -(ws * maxU)) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem budget_conservation_nonneg (b spent : Int) (h : spent <= b) :
    0 <= b - spent :=
  Int.sub_nonneg_of_le h

theorem spjr_cohesive_threshold (sTot ell uMax : Int)
    (hs : ell * uMax <= sTot) (h1 : 0 <= ell) (h2 : 0 <= uMax) :
    0 <= sTot :=
  Int.le_trans (Int.mul_nonneg h1 h2) hs

theorem kemeny_triangle_ineq_step (d1 d2 d3 : Int)
    (h12 : d1 <= d2 + d3) (h23 : d2 + d3 <= d1 + 10) :
    d1 <= d1 + 10 :=
  Int.le_trans h12 h23

theorem unanimous_agreement_zero_dist (maxU : Int) :
    maxU - maxU = 0 :=
  Int.sub_self maxU

theorem opposite_ranking_swap (u1 d1 : Int) (h : u1 + d1 = 10) :
    d1 + u1 = 10 := by
  rw [Int.add_comm, h]

theorem voter_weight_simplex_two (w1 w2 : Int) (h : w1 + w2 = 1) :
    1 - w1 = w2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem rank_priceability_slack (p cap : Int) (h : p <= cap) :
    p + 1 <= cap + 1 :=
  Int.add_le_add_right h 1

theorem sequential_eating_monotone (x1 x2 : Int) (h : x1 <= x2) :
    0 <= x2 - x1 :=
  Int.sub_nonneg_of_le h

theorem pair_count_four_cands : (4 : Nat) * (4 - 1) / 2 = 6 := rfl

theorem two_thirds_ratio_opposite : (2 : Int) * 3 >= 3 * 1 := by
  decide

theorem kemeny_weight_nonneg (w1 w2 : Int) (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= w1 + w2 :=
  Int.add_nonneg h1 h2

theorem proportional_coalition_quota (k q m : Int) (hk : 1 <= k) (hm : k * q <= m) (hq : 0 <= q) :
    q <= m := by
  have hk2 : 1 * q <= k * q := Int.mul_le_mul_of_nonneg_right hk hq
  rw [Int.one_mul] at hk2
  exact Int.le_trans hk2 hm

theorem pse_candidate_set_shrink (sNext sCur : Int) (h : sNext <= sCur) :
    0 <= sCur - sNext :=
  Int.sub_nonneg_of_le h

theorem utility_symmetry_add (uab uba : Int) (h : uab = uba) :
    uab - uba = 0 := by
  rw [h, Int.sub_self]

theorem harmonic_majorant_positive (h : Int) (hh : 1 <= h) :
    0 < h :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hh

theorem tail_bounded_lambda_order (l1 l2 : Int) (h : l2 <= l1) :
    l2 + 0 <= l1 := by
  rw [Int.add_zero]
  exact h

theorem trivial_one_candidate_pairs : (1 : Nat) * 0 / 2 = 0 := rfl

theorem zero_voter_payment : (0 : Int) + 0 = 0 := rfl

end KemenyRankAggregation
