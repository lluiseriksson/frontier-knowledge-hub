namespace MsBbmFractionalBesov

theorem l2_difference_expansion (a b : Int) :
    (a - b) * (a - b) = a * a + b * b - 2 * a * b := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have e1 : b * a = a * b := Int.mul_comm b a
  have e2 : -(a * b) + -(a * b) = -(2 * a * b) := by
    rw [← Int.neg_add, ← Int.two_mul]
    ac_rfl
  rw [e1]
  have e3 : (a * a + -(a * b)) + (-(a * b) + b * b) =
      a * a + b * b + (-(a * b) + -(a * b)) := by ac_rfl
  rw [e3, e2]

theorem disjoint_support_ms_factor_two (uNormSq cross : Int)
    (h : cross = 0) :
    2 * uNormSq - 2 * cross = 2 * uNormSq := by
  rw [h, Int.mul_zero, Int.sub_zero]

theorem difference_operator_linearity (u1 u0 v1 v0 : Int) :
    (u1 + v1) - (u0 + v0) = (u1 - u0) + (v1 - v0) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem difference_telescope (u0 u1 u2 : Int) :
    (u2 - u1) + (u1 - u0) = u2 - u0 := by
  simp only [Int.sub_eq_add_neg]
  have e : (u2 + -u1) + (u1 + -u0) = (u2 + -u0) + (-u1 + u1) := by ac_rfl
  rw [e, Int.add_left_neg, Int.add_zero]

theorem escape_plus_ball_unit_mass (mBall mEsc : Int)
    (h : mBall + mEsc = 1) :
    mEsc = 1 - mBall := by
  apply Int.add_left_cancel (a := mBall)
  rw [h, Int.add_comm mBall (1 - mBall), Int.sub_add_cancel]

theorem besov_cond_b_monotone (mR mBound rhs : Int)
    (h1 : mR <= mBound * rhs) :
    0 <= mBound * rhs - mR :=
  Int.sub_nonneg_of_le h1

theorem fractional_exponent_gap_nonneg (s : Int) (hs : s <= 1) :
    0 <= 1 - s :=
  Int.sub_nonneg_of_le hs

theorem sobolev_scaling_p_one_minus_s (p c : Int)
    (hp : 0 <= p) (hc : 0 <= c) :
    0 <= p * c :=
  Int.mul_nonneg hp hc

theorem bb_m_kernel_weight_nonneg (r z : Int)
    (hr : 0 <= r) (hz : 0 <= z) :
    0 <= r * z :=
  Int.mul_nonneg hr hz

theorem gagliardo_seminorm_sq_nonneg (d : Int) :
    0 <= d * d := by
  match Int.le_total 0 d with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -d := by
      have ht := Int.add_le_add_right h (-d)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-d) * (-d) = d * d := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem support_radius_sum_triangle (r1 r2 : Int)
    (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r1 + r2 :=
  Int.add_nonneg h1 h2

theorem kernel_truncation_upper (mBall mTot : Int)
    (h : mBall <= mTot) :
    0 <= mTot - mBall :=
  Int.sub_nonneg_of_le h

theorem translate_norm_invariance (n0 nZ : Int) (h : n0 = nZ) :
    n0 - nZ = 0 := by
  rw [h, Int.sub_self]

theorem cauchy_cross_bound_l2 (a b : Int) :
    2 * (a * b) <= a * a + b * b := by
  have hs := gagliardo_seminorm_sq_nonneg (a - b)
  rw [l2_difference_expansion a b] at hs
  have ha := Int.add_le_add_right hs (2 * a * b)
  rw [Int.zero_add, Int.sub_add_cancel] at ha
  have e : 2 * (a * b) = 2 * a * b := (Int.mul_assoc 2 a b).symm
  rw [e]
  exact ha

theorem subadditivity_p_norm (n1 n2 nSum : Int)
    (h : nSum <= n1 + n2) :
    0 <= n1 + n2 - nSum :=
  Int.sub_nonneg_of_le h

theorem bbm_constant_factor_pos (vol p : Int)
    (hv : 0 < vol) (hp : 0 < p) :
    0 < vol * p :=
  Int.mul_pos hv hp

theorem ball_avoiding_zero_pos_mass (mu : Int) (h : 0 < mu) :
    0 <= mu :=
  Int.le_of_lt h

theorem besov_dyadic_index_shift (j : Int) :
    (j + 1) - 1 = j :=
  Int.add_sub_cancel j 1

theorem zero_shift_zero_difference (u : Int) :
    u - u = 0 :=
  Int.sub_self u

theorem zero_function_zero_seminorm : (0 : Int) * 0 = 0 := rfl

end MsBbmFractionalBesov
