namespace DiffusionDensitySpeciationHessian

def mixScoreTwo (g1 s1 g2 s2 : Int) : Int := g1 * s1 + g2 * s2

def posteriorCenteredDiff (g1 g2 s1 s2 : Int) : Int :=
  g1 * (s1 - mixScoreTwo g1 s1 g2 s2) + g2 * (s2 - mixScoreTwo g1 s1 g2 s2)

def covTermTwo (g1 g2 s1 s2 mix : Int) : Int :=
  g1 * (s1 - mix) * (s1 - mix) + g2 * (s2 - mix) * (s2 - mix)

def tweedieScoreNum (alpha m x : Int) : Int := alpha * m - x

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hsq : x * x = (-x) * (-x) := (Int.neg_mul_neg x x).symm
    rw [hsq]
    exact Int.mul_nonneg hn hn

theorem vp_schedule_pythagorean_3_4_5 : (3 : Int) * 3 + 4 * 4 = 5 * 5 := by rfl

theorem vp_schedule_pythagorean_5_12_13 : (5 : Int) * 5 + 12 * 12 = 13 * 13 := by rfl

theorem mix_weights_normalized_3_2_1 : (3 : Int) + 2 + 1 = 6 := by rfl

theorem cov_term_nonneg (g1 g2 s1 s2 mix : Int) (h1 : 0 ≤ g1) (h2 : 0 ≤ g2) :
    0 ≤ covTermTwo g1 g2 s1 s2 mix := by
  unfold covTermTwo
  rw [Int.mul_assoc g1 (s1 - mix) (s1 - mix), Int.mul_assoc g2 (s2 - mix) (s2 - mix)]
  exact Int.add_nonneg
    (Int.mul_nonneg h1 (int_sq_nonneg (s1 - mix)))
    (Int.mul_nonneg h2 (int_sq_nonneg (s2 - mix)))

theorem cov_leverage_zero_when_equal (g1 g2 s : Int) :
    covTermTwo g1 g2 s s s = 0 := by
  unfold covTermTwo
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem mix_score_equal_components (g1 g2 s : Int) (h : g1 + g2 = 1) :
    mixScoreTwo g1 s g2 s = s := by
  unfold mixScoreTwo
  rw [← Int.add_mul g1 g2 s, h, Int.one_mul]

theorem posterior_centered_sum_zero (g1 g2 s1 s2 : Int) (h : g1 + g2 = 1) :
    posteriorCenteredDiff g1 g2 s1 s2 = 0 := by
  unfold posteriorCenteredDiff mixScoreTwo
  rw [Int.mul_sub, Int.mul_sub]
  have hs (a x1 b x2 : Int) : (a - x1) + (b - x2) = (a + b) - (x1 + x2) := by
    rw [@Int.sub_eq_add_neg a x1, @Int.sub_eq_add_neg b x2]
    rw [Int.add_assoc a (-x1) (b + -x2), Int.add_left_comm (-x1) b (-x2)]
    rw [← Int.add_assoc a b (-x1 + -x2), ← @Int.neg_add x1 x2]
    exact (@Int.sub_eq_add_neg (a + b) (x1 + x2)).symm
  rw [hs (g1 * s1) (g1 * (g1 * s1 + g2 * s2)) (g2 * s2) (g2 * (g1 * s1 + g2 * s2))]
  rw [← Int.add_mul g1 g2 (g1 * s1 + g2 * s2), h, Int.one_mul, Int.sub_self]

theorem tweedie_mix_linearity (g1 g2 alpha m1 m2 x : Int) (h : g1 + g2 = 1) :
    g1 * tweedieScoreNum alpha m1 x + g2 * tweedieScoreNum alpha m2 x =
      tweedieScoreNum alpha (g1 * m1 + g2 * m2) x := by
  unfold tweedieScoreNum
  rw [Int.mul_sub, Int.mul_sub, Int.mul_add alpha (g1 * m1) (g2 * m2)]
  have ha1 : g1 * (alpha * m1) = alpha * (g1 * m1) := by
    rw [← Int.mul_assoc g1 alpha m1, Int.mul_comm g1 alpha, Int.mul_assoc alpha g1 m1]
  have ha2 : g2 * (alpha * m2) = alpha * (g2 * m2) := by
    rw [← Int.mul_assoc g2 alpha m2, Int.mul_comm g2 alpha, Int.mul_assoc alpha g2 m2]
  rw [ha1, ha2]
  have hs (a x1 b x2 : Int) : (a - x1) + (b - x2) = (a + b) - (x1 + x2) := by
    rw [@Int.sub_eq_add_neg a x1, @Int.sub_eq_add_neg b x2]
    rw [Int.add_assoc a (-x1) (b + -x2), Int.add_left_comm (-x1) b (-x2)]
    rw [← Int.add_assoc a b (-x1 + -x2), ← @Int.neg_add x1 x2]
    exact (@Int.sub_eq_add_neg (a + b) (x1 + x2)).symm
  rw [hs (alpha * (g1 * m1)) (g1 * x) (alpha * (g2 * m2)) (g2 * x)]
  rw [← Int.add_mul g1 g2 x, h, Int.one_mul]

theorem tweedie_cov_scaling (alpha s1 s2 : Int) :
    (alpha * (s1 - s2)) * (alpha * (s1 - s2)) =
      (alpha * alpha) * ((s1 - s2) * (s1 - s2)) := by
  rw [Int.mul_assoc alpha (s1 - s2) (alpha * (s1 - s2))]
  rw [Int.mul_left_comm (s1 - s2) alpha (s1 - s2)]
  rw [← Int.mul_assoc alpha alpha ((s1 - s2) * (s1 - s2))]

theorem hessian_outer_rank1_nonneg (vx vy cx cy : Int) :
    0 ≤ (vx * cx + vy * cy) * (vx * cx + vy * cy) := by
  exact int_sq_nonneg (vx * cx + vy * cy)

theorem hessian_decomp_concrete_entry00 :
    3 * (-2) + 2 * (-1) + 1 * (-3) + (3 * 4 + 2 * 1 + 1 * 16 - 1 * 2) = 17 := by rfl

theorem posterior_mean_concrete_check :
    3 * 2 + 2 * (-1) + 1 * 4 = 8 := by rfl

theorem posterior_centered_concrete_check :
    3 * (2 * 6 - 8) + 2 * (-1 * 6 - 8) + 1 * (4 * 6 - 8) = 0 := by rfl

theorem cov_score_to_mean_scale_3_4_5 : (3 : Int) * 3 * 16 = 144 := by rfl

theorem ou_isotropic_neg_coeff_pos (sig2 : Int) (h : 0 < sig2) : 0 ≤ sig2 := by
  exact Int.le_of_lt h

theorem leverage_monotone_weight (g1 g2 q : Int) (hg : g1 ≤ g2) (hq : 0 ≤ q) :
    g1 * q ≤ g2 * q := by
  exact Int.mul_le_mul_of_nonneg_right hg hq

theorem speciation_eigenvalue_crosses_zero (lmin lmax : Int) (h1 : lmin < 0) (h2 : 0 < lmax) :
    lmin < lmax := by
  exact Int.lt_trans h1 h2

theorem mix_cov_dominates_avg_hessian (avg cov : Int) (h : 0 ≤ cov) :
    avg ≤ avg + cov := by
  exact Int.le_add_of_nonneg_right h

theorem two_component_diff_sq_nonneg (s1 s2 : Int) :
    0 ≤ (s1 - s2) * (s1 - s2) := by
  exact int_sq_nonneg (s1 - s2)

theorem bimodal_variance_symm (a b : Int) : (a - b) * (a - b) = (b - a) * (b - a) := by
  have hneg : a - b = -(b - a) := by
    rw [@Int.sub_eq_add_neg b a, @Int.neg_add b (-a), Int.neg_neg, Int.add_comm (-b) a]
    exact (@Int.sub_eq_add_neg a b).symm
  rw [hneg, Int.neg_mul_neg]

end DiffusionDensitySpeciationHessian
