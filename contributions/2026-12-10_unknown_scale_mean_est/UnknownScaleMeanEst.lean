namespace UnknownScaleMeanEst

theorem comp_defect_square_identity (a0 c0 e r : Int) :
    (2 * a0 * e - 2 * c0 * e * r + e * e * r * r) - (2 * a0 * e - c0 * c0) =
      (e * r - c0) * (e * r - c0) := by
  have hL : (2 * a0 * e - 2 * c0 * e * r + e * e * r * r) - (2 * a0 * e - c0 * c0) =
      (e * e * r * r + c0 * c0 + -(2 * c0 * e * r)) + (2 * a0 * e + -(2 * a0 * e)) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]
  have hR : (e * r - c0) * (e * r - c0) =
      e * e * r * r + c0 * c0 + -(2 * c0 * e * r) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    have e1 : e * r * (e * r) = e * e * r * r := by ac_rfl
    have e2 : c0 * (e * r) = c0 * e * r := by ac_rfl
    have e3 : e * r * c0 = c0 * e * r := by ac_rfl
    have e4 : -(c0 * e * r) + -(c0 * e * r) = -(2 * c0 * e * r) := by
      rw [← Int.neg_add, ← Int.two_mul]
      ac_rfl
    rw [e1, e2, e3]
    have e5 : (e * e * r * r + -(c0 * e * r)) + (-(c0 * e * r) + c0 * c0) =
        e * e * r * r + c0 * c0 + (-(c0 * e * r) + -(c0 * e * r)) := by ac_rfl
    rw [e5, e4]
  rw [hR]

theorem square_nonneg_int (x : Int) :
    0 <= x * x := by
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

theorem comp_defect_lower_bound (a0 c0 e r : Int) :
    2 * a0 * e - c0 * c0 <= 2 * a0 * e - 2 * c0 * e * r + e * e * r * r := by
  have hs := square_nonneg_int (e * r - c0)
  rw [← comp_defect_square_identity a0 c0 e r] at hs
  have ha := Int.add_le_add_right hs (2 * a0 * e - c0 * c0)
  rw [Int.zero_add, Int.sub_add_cancel] at ha
  exact ha

theorem scalar_balance_cleared (q1 q2 a sb : Int)
    (h : 3 * q1 + 3 * q2 - a - 3 * sb = -3) :
    3 * (q1 + q2 - sb) = a - 3 := by
  have h1 : 3 * (q1 + q2 - sb) = (3 * q1 + 3 * q2 - 3 * sb) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have h2 : (3 * q1 + 3 * q2 - a - 3 * sb) + a = (3 * q1 + 3 * q2 - 3 * sb) := by
    simp only [Int.sub_eq_add_neg]
    have e1 : (3 * q1 + 3 * q2 + -a + -(3 * sb)) + a =
        (3 * q1 + 3 * q2 + -(3 * sb)) + (-a + a) := by ac_rfl
    rw [e1, Int.add_left_neg, Int.add_zero]
  rw [h1, ← h2, h]
  rw [Int.add_comm, Int.sub_eq_add_neg]

theorem quadratic_margin_nonneg (b r : Int) :
    0 <= (b * r) * (b * r) :=
  square_nonneg_int (b * r)

theorem gaussian_window_order (d l n : Int)
    (hd : 0 < d) (hdl : d <= l) (hln : l <= n) :
    0 < n :=
  Int.lt_of_lt_of_le (Int.lt_of_lt_of_le hd hdl) hln

theorem gaussian_window_ratio_product (d l n eps1 eps2 : Int)
    (hl : 0 <= l) (hd : d <= eps1 * l) (hl2 : l <= eps2 * n)
    (he1 : 0 <= eps1) :
    d <= eps1 * eps2 * n := by
  have h_guard := hl
  have hm := Int.mul_le_mul_of_nonneg_left hl2 he1
  have ha : eps1 * (eps2 * n) = eps1 * eps2 * n := by ac_rfl
  rw [ha] at hm
  exact Int.le_trans hd hm

theorem cutoff_c_lower_bound (invC : Int) (h : invC <= 3500) :
    0 <= 3500 - invC :=
  Int.sub_nonneg_of_le h

theorem trace_constraint_equality (trC tau : Int) (h : trC = tau) :
    trC - tau = 0 := by
  rw [h, Int.sub_self]

theorem score_penalty_nonneg (b : Int) (hb : 0 <= b) (diff : Int) (hd : 0 <= diff) :
    0 <= b * diff :=
  Int.mul_nonneg hb hd

theorem estimation_radius_monotone (r1 r2 : Int) (h : r1 <= r2)
    (h1 : 0 <= r1) :
    r1 * r1 <= r2 * r2 := by
  have h2 : 0 <= r2 := Int.le_trans h1 h
  exact Int.mul_le_mul h h h1 h2

theorem sample_split_sum (n1 n2 n : Int) (h : n1 + n2 = n) :
    n - n1 = n2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem variance_shift_invariance (x mu c : Int) :
    (x + c) - (mu + c) = x - mu := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e1 : x + c + (-mu + -c) = (x + -mu) + (c + -c) := by ac_rfl
  rw [e1, Int.add_right_neg, Int.add_zero]

theorem confidence_prob_complement (delta : Int) (h0 : 0 <= delta) (h1 : delta <= 1) :
    0 <= 1 - delta ∧ 1 - delta <= 1 := by
  have p1 := Int.sub_nonneg_of_le h1
  have p2 : 1 - delta <= 1 := by
    have ht := Int.add_le_add_left (Int.neg_nonpos_of_nonneg h0) 1
    rw [Int.add_zero] at ht
    simpa only [Int.sub_eq_add_neg] using ht
  exact ⟨p1, p2⟩

theorem cov_trace_sum_diag (c11 c22 c33 : Int)
    (h1 : 0 <= c11) (h2 : 0 <= c22) (h3 : 0 <= c33) :
    0 <= c11 + c22 + c33 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem block_count_ratio_product (n l d r0 ns : Int)
    (hl : d * r0 <= l) (hn : l * ns <= n) (hns : 0 <= ns) :
    d * r0 * ns <= n :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_right hl hns) hn

theorem unknown_scale_factor_identity (tau1 tau2 : Int)
    (h : tau1 = tau2) :
    tau1 * tau2 = tau1 * tau1 := by
  rw [h]

theorem recovery_cost_pos (lam gamma : Int)
    (hl : 0 <= lam) (hg : 0 <= gamma) :
    0 <= lam * gamma :=
  Int.mul_nonneg hl hg

theorem empirical_mean_zero_sum (e1 e2 : Int) (h : e1 + e2 = 0) :
    e2 = -e1 :=
  Int.add_left_cancel (a := e1) (by rw [h, Int.add_right_neg])

theorem gaussian_leading_const_unit : (1 : Int) * 1 = 1 := rfl

end UnknownScaleMeanEst
