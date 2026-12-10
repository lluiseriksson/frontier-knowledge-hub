namespace BootstrappedPearsonFBST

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

theorem lagrange_two_point_identity (x1 x2 y1 y2 : Int) :
    (x1 * x1 + x2 * x2) * (y1 * y1 + y2 * y2) - (x1 * y1 + x2 * y2) * (x1 * y1 + x2 * y2) =
    (x1 * y2 - x2 * y1) * (x1 * y2 - x2 * y1) := by
  have hL : (x1 * x1 + x2 * x2) * (y1 * y1 + y2 * y2) - (x1 * y1 + x2 * y2) * (x1 * y1 + x2 * y2) =
      (x1 * x1 * (y2 * y2) + x2 * x2 * (y1 * y1) + (-(x1 * x2 * y1 * y2) + -(x1 * x2 * y1 * y2))) +
      ((x1 * x1 * (y1 * y1) + -(x1 * x1 * (y1 * y1))) + (x2 * x2 * (y2 * y2) + -(x2 * x2 * (y2 * y2)))) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add]
    ac_rfl
  have hR : (x1 * y2 - x2 * y1) * (x1 * y2 - x2 * y1) =
      x1 * x1 * (y2 * y2) + x2 * x2 * (y1 * y1) + (-(x1 * x2 * y1 * y2) + -(x1 * x2 * y1 * y2)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    ac_rfl
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem pearson_cauchy_schwarz_two (x1 x2 y1 y2 : Int) :
    (x1 * y1 + x2 * y2) * (x1 * y1 + x2 * y2) <= (x1 * x1 + x2 * x2) * (y1 * y1 + y2 * y2) := by
  apply Int.le_of_sub_nonneg
  rw [lagrange_two_point_identity]
  exact sq_nonneg _

theorem affine_shift_cancels_mean (x m b : Int) :
    (x + b) - (m + b) = x - m := by
  have hL : (x + b) - (m + b) = (x + -m) + (b + -b) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  have hR : x - m = x + -m := by simp only [Int.sub_eq_add_neg]
  rw [hL, hR, Int.add_right_neg, Int.add_zero]

theorem pearson_scale_invariance_cleared (a c sxy sxx syy : Int) :
    (a * c * sxy) * (a * c * sxy) * (sxx * syy) =
    (sxy * sxy) * ((a * a * sxx) * (c * c * syy)) := by
  ac_rfl

theorem t_stat_cleared_identity (t2 sxy2 sxx syy nm2 : Int)
    (h : t2 * (sxx * syy - sxy2) = nm2 * sxy2) :
    t2 * (sxx * syy) = (t2 + nm2) * sxy2 := by
  have h1 : t2 * (sxx * syy) = t2 * (sxx * syy - sxy2) + t2 * sxy2 := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
    have hA : t2 * (sxx * syy) + -(t2 * sxy2) + t2 * sxy2 =
        t2 * (sxx * syy) + (t2 * sxy2 + -(t2 * sxy2)) := by ac_rfl
    rw [hA, Int.add_right_neg, Int.add_zero]
  rw [h1, h, Int.add_mul, Int.add_comm (nm2 * sxy2) (t2 * sxy2)]

theorem fbst_evidence_complement (ev oneMinusEv : Int)
    (h : ev + oneMinusEv = 1) :
    oneMinusEv = 1 - ev := by
  have h1 : oneMinusEv = (ev + oneMinusEv) - ev := by
    simp only [Int.sub_eq_add_neg]
    have hs : ev + oneMinusEv + -ev = oneMinusEv + (ev + -ev) := by ac_rfl
    rw [hs, Int.add_right_neg, Int.add_zero]
  rw [h1, h]

theorem null_rho_zero_covariance (cov : Int) (h : cov = 0) :
    cov * cov = 0 := by
  rw [h, Int.mul_zero]

theorem degrees_freedom_n_minus_two (n : Nat) (hn : 3 <= n) :
    1 <= n - 2 :=
  Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (Nat.lt_succ_self 2) hn)

theorem bootstrap_quantile_order (qLo qHi : Int) (h : qLo <= qHi) :
    0 <= qHi - qLo :=
  Int.sub_nonneg_of_le h

theorem sample_variance_sum_nonneg (d1 d2 d3 : Int) :
    0 <= d1 * d1 + d2 * d2 + d3 * d3 :=
  Int.add_nonneg (Int.add_nonneg (sq_nonneg d1) (sq_nonneg d2)) (sq_nonneg d3)

theorem collinear_zero_defect_saturates (sxx syy sxy : Int)
    (h : sxx * syy - sxy * sxy = 0) :
    sxy * sxy = sxx * syy := by
  have h1 : sxy * sxy = sxx * syy - (sxx * syy - sxy * sxy) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have hs : sxx * syy + (-(sxx * syy) + sxy * sxy) = sxy * sxy + (sxx * syy + -(sxx * syy)) := by ac_rfl
    rw [hs, Int.add_right_neg, Int.add_zero]
  rw [h1, h, Int.sub_zero]

theorem r_sq_nonneg_from_numerator (sxy d : Int) (hd : 0 <= d) :
    0 <= (sxy * sxy) * d :=
  Int.mul_nonneg (sq_nonneg sxy) hd

theorem dirichlet_prior_weight_sum (w1 w2 w3 : Int)
    (h1 : 0 <= w1) (h2 : 0 <= w2) (h3 : 0 <= w3) :
    0 <= w1 + w2 + w3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem bayes_credible_interval_width (hi lo : Int) (h : lo <= hi) :
    0 <= hi - lo :=
  Int.sub_nonneg_of_le h

theorem fisher_z_symm_gap (r : Int) :
    (1 + r) + (1 - r) = 2 := by
  have hL : (1 + r) + (1 - r) = (1 + 1) + (r + -r) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]
  rfl

theorem posterior_mean_linearity (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem MonteCarlo_count_positive (B : Nat) (hB : 1 <= B) :
    0 < B := hB

theorem bivariate_symmetry_r (sxy : Int) :
    sxy * 1 = 1 * sxy :=
  Int.mul_comm sxy 1

theorem power_curve_monotone_rho (p1 p2 : Int) (h : p1 <= p2) :
    0 <= p2 - p1 :=
  Int.sub_nonneg_of_le h

end BootstrappedPearsonFBST
