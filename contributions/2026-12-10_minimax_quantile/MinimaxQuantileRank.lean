namespace MinimaxQuantileRank

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := by
      have ht := Int.add_le_add_right h (-x)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem minimax_theta_equalization_cleared (A B thNum thDen : Int)
    (h1 : thNum = B) (h2 : thDen = A + B) :
    thNum * A = (thDen - thNum) * B := by
  rw [h1, h2]
  have h1s : (A + B) - B = A + (B + -B) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [h1s, Int.add_right_neg, Int.add_zero]
  exact Int.mul_comm B A

theorem minimax_theta_in_unit_interval (A B : Int)
    (hA : 0 <= A) (hB : 0 <= B) :
    0 <= B ∧ B <= A + B := by
  constructor
  · exact hB
  · have ht := Int.add_le_add_right hA B
    simpa only [Int.zero_add] using ht

theorem cov_mixture_quad_form_nonneg (t rho u0 u1 : Int)
    (ht : 0 <= t) (hr0 : 0 <= rho) (hr1 : rho <= 1) :
    0 <= t * rho * (u0 * u0) + t * (1 - rho) * (u1 * u1) :=
  Int.add_nonneg
    (Int.mul_nonneg (Int.mul_nonneg ht hr0) (sq_nonneg u0))
    (Int.mul_nonneg (Int.mul_nonneg ht (Int.sub_nonneg_of_le hr1)) (sq_nonneg u1))

theorem cov_mixture_det_nonneg (c1 c2 b00 b01 b10 b11 : Int)
    (hc1 : 0 <= c1) (hc2 : 0 <= c2) :
    0 <= c1 * c2 * ((b00 * b11 - b01 * b10) * (b00 * b11 - b01 * b10)) :=
  Int.mul_nonneg (Int.mul_nonneg hc1 hc2) (sq_nonneg _)

theorem quantile_var_upper_four_cleared (tau : Int) :
    4 * (tau * (1 - tau)) <= 1 := by
  have hid : 4 * (tau * (1 - tau)) = 1 - (2 * tau - 1) * (2 * tau - 1) := by
    have hL : 4 * (tau * (1 - tau)) = 4 * tau + -(4 * (tau * tau)) := by
      simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
    have hR : 1 - (2 * tau - 1) * (2 * tau - 1) =
        4 * tau + -(4 * (tau * tau)) + (1 + -1) := by
      have h4 : (2 * tau) * (2 * tau) = 4 * (tau * tau) := by
        rw [show (4 : Int) = 2 * 2 by rfl]
        ac_rfl
      have h2 : 2 * tau + 2 * tau = 4 * tau := by
        rw [show (4 : Int) = 2 + 2 by rfl, Int.add_mul]
      simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
      simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
      simp only [Int.neg_add, Int.neg_neg]
      rw [h4]
      have hA : 1 + (-(4 * (tau * tau)) + 2 * tau + (2 * tau + -1)) =
          (2 * tau + 2 * tau) + -(4 * (tau * tau)) + (1 + -1) := by ac_rfl
      rw [hA, h2]
    rw [hL, hR, Int.add_right_neg, Int.add_zero]
  rw [hid]
  apply Int.le_of_sub_nonneg
  have hd : 1 - (1 - (2 * tau - 1) * (2 * tau - 1)) =
      (2 * tau - 1) * (2 * tau - 1) + (1 + -1) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hd, Int.add_right_neg, Int.add_zero]
  exact sq_nonneg (2 * tau - 1)

theorem rank_score_quad_stat_nonneg (th proj1 proj2 : Int)
    (h0 : 0 <= th) (h1 : th <= 1) :
    0 <= th * (proj1 * proj1) + (1 - th) * (proj2 * proj2) :=
  Int.add_nonneg
    (Int.mul_nonneg h0 (sq_nonneg proj1))
    (Int.mul_nonneg (Int.sub_nonneg_of_le h1) (sq_nonneg proj2))

theorem orthogonal_shift_scale_split (d1 p0 p1 : Int) (h : d1 * p0 + d1 * p1 = 0) :
    d1 * (p0 + p1) = 0 := by
  rw [Int.mul_add]
  exact h

theorem weighted_average_power_monotone (pLo pHi : Int) (h : pLo <= pHi) :
    0 <= pHi - pLo :=
  Int.sub_nonneg_of_le h

theorem information_matrix_symm_entry (m12 m21 : Int) (h : m12 = m21) :
    m12 - m21 = 0 := by
  rw [h, Int.sub_self]

theorem one_minus_theta_dual_weight (th : Int) :
    th + (1 - th) = 1 := by
  simp only [Int.sub_eq_add_neg]
  have h : th + (1 + -th) = 1 + (th + -th) := by ac_rfl
  rw [h, Int.add_right_neg, Int.add_zero]

theorem score_vector_bilinear_symm (s1 s2 m12 : Int) :
    s1 * m12 * s2 = s2 * m12 * s1 := by
  ac_rfl

theorem quantile_pair_count_min : (1 : Nat) < 2 :=
  Nat.lt_succ_self 1

theorem equal_weight_half_denom : (1 : Nat) + 1 = 2 := rfl

theorem positive_scale_preserves_minimax (c A B : Int) (hc : 0 <= c) (hA : 0 <= A) (hB : 0 <= B) :
    0 <= c * (A + B) :=
  Int.mul_nonneg hc (Int.add_nonneg hA hB)

theorem local_alternative_power_gap (ncMax ncMin : Int) (h : ncMin <= ncMax) :
    0 <= ncMax - ncMin :=
  Int.sub_nonneg_of_le h

theorem precision_diag_sum_nonneg (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 :=
  Int.add_nonneg h1 h2

theorem check_function_piecewise_gap (tau : Int) (h : tau <= 1) :
    0 <= 1 - tau :=
  Int.sub_nonneg_of_le h

theorem sample_size_normalization_pos (n : Nat) (hn : 1 <= n) :
    0 < n := hn

theorem convex_risk_envelope_bound (r1 r2 m : Int) (h1 : r1 <= m) (h2 : r2 <= m) :
    r1 <= m ∧ r2 <= m :=
  ⟨h1, h2⟩

end MinimaxQuantileRank
