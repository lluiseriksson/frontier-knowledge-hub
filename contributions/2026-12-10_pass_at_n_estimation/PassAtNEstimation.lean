namespace PassAtNEstimation

theorem chebyshev_error_scale_eight (p : Int) (hp0 : 0 <= p) (hp1 : p <= 2) :
    -1 <= (2 * p - 2) * (2 * p - 2) - 1 ∧ (2 * p - 2) * (2 * p - 2) - 1 <= 3 := by
  have _gp0 := hp0
  have _gp1 := hp1
  have hsq : 0 <= (2 * p - 2) * (2 * p - 2) := by
    match Int.le_total 0 (2 * p - 2) with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -(2 * p - 2) := by
        have ht := Int.add_le_add_right h (-(2 * p - 2))
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-(2 * p - 2)) * (-(2 * p - 2)) = (2 * p - 2) * (2 * p - 2) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  have lo : -1 <= (2 * p - 2) * (2 * p - 2) - 1 := by
    have ht := Int.sub_le_sub_right hsq 1
    rw [Int.zero_sub] at ht
    exact ht
  have hbd_lo : -2 <= 2 * p - 2 := by
    have ht := Int.mul_le_mul_of_nonneg_left hp0 (Int.le.intro 2 rfl : (0 : Int) <= 2)
    rw [Int.mul_zero] at ht
    have h2 := Int.sub_le_sub_right ht 2
    rw [Int.zero_sub] at h2
    exact h2
  have hbd_hi : 2 * p - 2 <= 2 := by
    have ht := Int.mul_le_mul_of_nonneg_left hp1 (Int.le.intro 2 rfl : (0 : Int) <= 2)
    have h2 := Int.sub_le_sub_right ht 2
    rw [show (2 : Int) * 2 - 2 = 2 by rfl] at h2
    exact h2
  have hsq_hi : (2 * p - 2) * (2 * p - 2) <= 4 := by
    match Int.le_total 0 (2 * p - 2) with
    | Or.inl h => exact Int.mul_le_mul hbd_hi hbd_hi h (Int.le.intro 2 rfl)
    | Or.inr h =>
      have hn : 0 <= -(2 * p - 2) := by
        have ht := Int.add_le_add_right h (-(2 * p - 2))
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hn2 : -(2 * p - 2) <= 2 := by
        have ht := Int.neg_le_neg hbd_lo
        rw [Int.neg_neg] at ht
        exact ht
      have hs : (-(2 * p - 2)) * (-(2 * p - 2)) = (2 * p - 2) * (2 * p - 2) := by
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_le_mul hn2 hn2 hn (Int.le.intro 2 rfl)
  have hi : (2 * p - 2) * (2 * p - 2) - 1 <= 3 := by
    have ht := Int.sub_le_sub_right hsq_hi 1
    rw [show (4 : Int) - 1 = 3 by rfl] at ht
    exact ht
  exact ⟨lo, hi⟩

theorem duality_diameter_nonneg (e : Int) (he : 0 <= e) :
    0 <= 2 * e :=
  Int.mul_nonneg (Int.le.intro 2 rfl) he

theorem failure_prob_complement (rn : Int) (h0 : 0 <= rn) (h1 : rn <= 1) :
    0 <= 1 - rn ∧ 1 - rn <= 1 := by
  have lo := Int.sub_nonneg_of_le h1
  have hi : 1 - rn <= 1 := by
    have ht := Int.add_le_add_right h0 (1 - rn)
    rw [Int.zero_add, Int.add_comm rn (1 - rn), Int.sub_add_cancel] at ht
    exact ht
  exact ⟨lo, hi⟩

theorem bernstein_weight_b4_sum : (1 : Nat) + 4 + 6 + 4 + 1 = 16 := rfl

theorem sample_count_below_budget (c b : Nat) (h : c <= b) :
    (b - c) + c = b :=
  Nat.sub_add_cancel h

theorem horizon_budget_order (b n : Nat) (h : b < n) :
    1 <= n - b :=
  Nat.sub_pos_of_lt h

theorem population_variance_excess (vp vf : Int) (h : vf <= vp) :
    0 <= vp - vf :=
  Int.sub_nonneg_of_le h

theorem adaptive_width_double_alpha (a : Int) (ha : 0 <= a) (h2 : 2 * a <= 1) :
    0 <= 1 - 2 * a := by
  have _g := ha
  exact Int.sub_nonneg_of_le h2

theorem horizon_scale_min_le_sq (b2 blm h : Int) (h1 : h <= b2) (h2 : 0 <= b2) :
    h <= b2 + 0 := by
  have _gb := h2
  have _gm := blm
  rw [Int.add_zero]
  exact h1

theorem unit_prob_in_interval (p : Int) (h0 : 0 <= p) (h1 : p <= 1) :
    p * (1 - p) <= 1 := by
  have hs := Int.sub_nonneg_of_le h1
  have h1p : 1 - p <= 1 := by
    have ht := Int.add_le_add_right h0 (1 - p)
    rw [Int.zero_add, Int.add_comm p (1 - p), Int.sub_add_cancel] at ht
    exact ht
  have hm := Int.mul_le_mul h1 h1p hs (Int.le.intro 1 rfl)
  rw [Int.one_mul] at hm
  exact hm

theorem binomial_c_four_two : (4 : Nat) * 3 / 2 = 6 := rfl

theorem pass_n_monotone_in_n (r1 r2 : Int) (h : r2 <= r1) :
    1 - r1 <= 1 - r2 :=
  Int.sub_le_sub_left h 1

theorem unbiased_estimator_bias_zero (b : Int) (h : b = 0) :
    b * b = 0 := by
  rw [h, Int.mul_zero]

theorem hinge_positive_part_nonneg (x : Int) (h : 0 <= x) :
    0 <= x + 0 := by
  rw [Int.add_zero]
  exact h

theorem trial_units_count_pos (m : Int) (hm : 1 <= m) :
    0 < m :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hm

theorem risk_convergence_monotone (r1 r2 : Int) (h : r2 <= r1) :
    0 <= r1 - r2 :=
  Int.sub_nonneg_of_le h

theorem b_squared_nonneg (b : Int) :
    0 <= b * b := by
  match Int.le_total 0 b with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -b := by
      have ht := Int.add_le_add_right h (-b)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-b) * (-b) = b * b := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem discrete_mixture_two_points : (1 : Nat) + 1 = 2 := rfl

theorem tail_prob_factor_four : (4 : Nat) * 1 = 4 := rfl

theorem zero_pass_prob_zero : (0 : Int) * 1 = 0 := rfl

end PassAtNEstimation
