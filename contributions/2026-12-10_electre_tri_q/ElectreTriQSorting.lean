namespace ElectreTriQSorting

theorem quantile_midpoint_lower_bound (lo hi : Int) (h : lo <= hi) :
    2 * lo <= lo + hi := by
  have h1 := Int.add_le_add_left h lo
  simpa only [Int.two_mul] using h1

theorem quantile_midpoint_upper_bound (lo hi : Int) (h : lo <= hi) :
    lo + hi <= 2 * hi := by
  have h1 := Int.add_le_add_right h hi
  simpa only [Int.two_mul] using h1

theorem profile_ordering_monotone (g11 g12 g21 g22 : Int)
    (h1 : g11 <= g12) (h2 : g12 <= g21) (h3 : g21 <= g22) :
    g11 + g12 <= g21 + g22 :=
  Int.add_le_add (Int.le_trans h1 h2) (Int.le_trans h2 h3)

theorem cumulative_proportion_step (piCur rho : Int) (h : 0 <= rho) :
    piCur <= piCur + rho := by
  have h1 := Int.add_le_add_left h piCur
  simpa only [Int.add_zero] using h1

theorem geometric_weight_symmetric_dist (h c : Int) :
    (h - c) + (c - h) = 0 := by
  have hL : (h - c) + (c - h) = (h + -h) + (c + -c) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL]
  simp only [Int.add_right_neg, Int.add_zero]

theorem affine_rescaling_quantile_equiv (a b lo hi : Int) :
    (a * lo + b) + (a * hi + b) = a * (lo + hi) + 2 * b := by
  rw [Int.mul_add, Int.two_mul]
  ac_rfl

theorem kappa_bracket_monotone (b q : Int) (hq : 0 <= q) :
    b - q <= b + q := by
  apply Int.le_of_sub_nonneg
  have hd : (b + q) - (b - q) = (q + q) + (b + -b) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hd, Int.add_right_neg, Int.add_zero]
  exact Int.add_nonneg hq hq

theorem strict_above_implies_indiff_above (g b q : Int)
    (hq : 0 <= q) (h : b + q < g) :
    b - q <= g :=
  Int.le_trans (kappa_bracket_monotone b q hq) (Int.le_of_lt h)

theorem agreement_count_le_total (agree m : Nat) (h : agree <= m) :
    m - agree + agree = m :=
  Nat.sub_add_cancel h

theorem separability_rank_positive (s : Nat) (hs : 1 <= s) :
    0 < s := hs

theorem outlier_resistance_rank_shift (m k : Nat) (h : k < m) :
    1 <= m - k :=
  Nat.sub_pos_of_lt h

theorem boundary_profile_count (k : Nat) (hk : 2 <= k) :
    1 <= k - 1 :=
  Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) hk)

theorem weight_normalization_positive (r1 r2 : Int) (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r1 + r2 :=
  Int.add_nonneg h1 h2

theorem linear_scale_preserves_order (a x y : Int) (ha : 0 <= a) (hxy : x <= y) :
    a * x <= a * y :=
  Int.mul_le_mul_of_nonneg_left hxy ha

theorem translation_preserves_order (b x y : Int) (hxy : x <= y) :
    x + b <= y + b :=
  Int.add_le_add_right hxy b

theorem midpoint_tie_collapse (g : Int) :
    g + g = 2 * g := by
  rw [Int.two_mul]

theorem concordance_threshold_band (p q : Int) (h : q <= p) :
    0 <= p - q :=
  Int.sub_nonneg_of_le h

theorem sorting_category_lower_at_least_one (c : Nat) :
    1 <= 1 + c :=
  Nat.le_add_right 1 c

theorem profile_gap_nonneg (b1 b2 : Int) (h : b1 <= b2) :
    0 <= b2 - b1 :=
  Int.sub_nonneg_of_le h

theorem exact_disagreement_complement (m agree disagree : Nat)
    (h : agree + disagree = m) :
    disagree <= m := by
  rw [← h]
  exact Nat.le_add_left disagree agree

end ElectreTriQSorting
