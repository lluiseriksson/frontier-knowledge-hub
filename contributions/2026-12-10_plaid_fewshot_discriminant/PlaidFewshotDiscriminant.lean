namespace PlaidFewshotDiscriminant

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem centered_mean_zero_two (x1 x2 m : Int) (h : x1 + x2 = 2 * m) :
    (x1 - m) + (x2 - m) = 0 := by
  rw [Int.two_mul] at h
  simp only [Int.sub_eq_add_neg]
  have g : x1 + -m + (x2 + -m) = (x1 + x2) + (-m + -m) := by ac_rfl
  rw [g, h]
  have g2 : m + m + (-m + -m) = (m + -m) + (m + -m) := by ac_rfl
  rw [g2, Int.add_right_neg, Int.add_zero]

theorem sample_cov_reg_strict_pos (s eps : Int) (hs : 0 <= s) (he : 0 < eps) :
    0 < s + eps :=
  Int.lt_of_lt_of_le he (Int.le_add_of_nonneg_left hs)

theorem pooled_shrinkage_floor (lam wcov : Int)
    (hl : 0 < lam) (hw : 0 <= wcov) :
    0 < wcov + lam :=
  Int.lt_of_lt_of_le hl (Int.le_add_of_nonneg_left hw)

theorem shrinkage_weights_sum (lam : Int) :
    (1 - lam) + lam = 1 :=
  Int.sub_add_cancel 1 lam

theorem bessel_denominator_pos (a : Nat) (ha : 2 <= a) :
    0 < a - 1 :=
  Nat.sub_pos_of_lt ha

theorem within_class_count_pos (n m : Nat) (hn : 1 <= n) :
    0 < n + m :=
  Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn) (Nat.le_add_right n m)

theorem covariance_quadratic_nonneg (c1 c2 : Int) :
    0 <= c1 * c1 + c2 * c2 :=
  Int.add_nonneg (sq_nonneg c1) (sq_nonneg c2)

theorem discriminant_matrix_sym (s12 s21 : Int) (h : s12 = s21) :
    s12 - s21 = 0 := by
  rw [h, Int.sub_self]

theorem patch_grid_pos (h w : Nat) (hh : 1 <= h) (hw : 1 <= w) :
    0 < h * w :=
  Nat.mul_pos (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hh)
    (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hw)

theorem identity_trace_factor (lam : Int) (hl : 0 <= lam) :
    0 <= 2 * lam :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hl

theorem pos_neg_class_count : (1 : Nat) + 1 = 2 := rfl

theorem latent_feature_gap (mp mn : Int) (h : mn <= mp) :
    0 <= mp - mn :=
  Int.sub_nonneg_of_le h

theorem gaussian_likelihood_diff (d1 d2 : Int) (h : d1 <= d2) :
    0 <= d2 - d1 :=
  Int.sub_nonneg_of_le h

theorem covariance_diag_trace (s1 s2 : Int) :
    s1 + s2 = s2 + s1 :=
  Int.add_comm s1 s2

theorem log_det_matrix_minor (a b c : Int) (h : b * b < a * c) :
    0 < a * c - b * b :=
  Int.sub_pos_of_lt h

theorem upsample_layer_monotone (l : Nat) : l < l + 1 := Nat.lt_succ_self l

theorem zero_mean_identical_samples (m : Int) : m - m = 0 := Int.sub_self m

theorem pooled_weighted_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem shrinkage_lambda_complement (lam : Int) (hl : lam <= 1) :
    0 <= 1 - lam :=
  Int.sub_nonneg_of_le hl

theorem zero_regularization_limit : (0 : Int) * 1 = 0 := rfl

end PlaidFewshotDiscriminant
