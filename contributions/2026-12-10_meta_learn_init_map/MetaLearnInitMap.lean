namespace MetaLearnInitMap

theorem marginal_cov_trace_decompose (trPhi trX n s0 s1 : Int) :
    (trPhi + (trX + n * s0 + n * s1)) = trPhi + trX + n * (s0 + s1) := by
  rw [Int.mul_add]
  ac_rfl

theorem marginal_quadratic_monotone (qPhi qX qNoise : Int)
    (hp : 0 <= qPhi) (hx : 0 <= qX) :
    qNoise <= qPhi + qX + qNoise := by
  have hpq : 0 <= qPhi + qX := Int.add_nonneg hp hx
  have ht := Int.add_le_add_right hpq qNoise
  rw [Int.zero_add] at ht
  exact ht

theorem scalar_woodbury_variance_match (x p0 s0 : Int) :
    p0 * s0 + x * x * p0 * s0 - p0 * s0 = x * x * p0 * s0 := by
  rw [Int.add_comm (p0 * s0), Int.add_sub_cancel]

theorem scalar_marginal_var_pos (x p0 s0 : Int)
    (hp : 0 <= p0) (hs : 0 < s0) :
    0 < x * x * p0 + s0 := by
  have hsq : 0 <= x * x := by
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -x := by
        have ht := Int.add_le_add_right h (-x)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have he : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← he]
      exact Int.mul_nonneg hn hn
  have hxp : 0 <= x * x * p0 := Int.mul_nonneg hsq hp
  exact Int.lt_of_lt_of_le hs (by have t := Int.add_le_add_right hxp s0; rw [Int.zero_add] at t; exact t)

theorem rank_one_outer_quad_nonneg (x p0 : Int) (hp : 0 <= p0) :
    0 <= p0 * (x * x) := by
  have hsq : 0 <= x * x := by
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -x := by
        have ht := Int.add_le_add_right h (-x)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have he : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← he]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hp hsq

theorem hierarchical_noise_additive (s0 s1 : Int)
    (h0 : 0 < s0) (h1 : 0 <= s1) :
    0 < s0 + s1 :=
  Int.lt_of_lt_of_le h0 (by have t := Int.add_le_add_left h1 s0; rw [Int.add_zero] at t; exact t)

theorem meta_init_shift_residual (xm phiMu c : Int) :
    (xm + c) - (phiMu + c) = xm - phiMu := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : xm + c + (-phiMu + -c) = (xm + -phiMu) + (c + -c) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem symmetric_cov_entry_comm (p0 x1 x2 : Int) :
    x1 * p0 * x2 = x2 * p0 * x1 := by
  ac_rfl

theorem task_prior_cov_level_monotone (v1 v2 : Int) (h : 0 <= v2) :
    v1 <= v1 + v2 := by
  have ht := Int.add_le_add_left h v1
  rw [Int.add_zero] at ht
  exact ht

theorem neg_log_lik_nonneg_quad (r sigInv : Int)
    (hs : 0 <= sigInv) :
    0 <= sigInv * (r * r) :=
  rank_one_outer_quad_nonneg r sigInv hs

theorem sample_size_noise_prod (n s2 : Int) (hn : 0 <= n) (hs : 0 <= s2) :
    0 <= n * s2 :=
  Int.mul_nonneg hn hs

theorem posterior_precision_monotone (pPrior pData : Int) (hd : 0 <= pData) :
    pPrior <= pPrior + pData := by
  have ht := Int.add_le_add_left hd pPrior
  rw [Int.add_zero] at ht
  exact ht

theorem diagonal_p0_trace_sum (p1 p2 : Int) (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 + p2 :=
  Int.add_nonneg h1 h2

theorem gaussian_mean_map_linearity (a m1 m2 : Int) :
    a * (m1 + m2) = a * m1 + a * m2 :=
  Int.mul_add a m1 m2

theorem map_estimate_improvement (lInit lRand : Int) (h : lInit <= lRand) :
    0 <= lRand - lInit :=
  Int.sub_nonneg_of_le h

theorem batch_task_nll_sum_comm (j1 j2 : Int) :
    j1 + j2 = j2 + j1 :=
  Int.add_comm j1 j2

theorem inner_loop_step_count (k1 k2 : Nat) :
    k1 + k2 = k2 + k1 :=
  Nat.add_comm k1 k2

theorem isotropic_feature_cov_pos (sx2 : Int) (h : 0 < sx2) :
    0 <= sx2 :=
  Int.le_of_lt h

theorem meta_prior_zero_noise_limit (trX : Int) :
    trX + 0 = trX :=
  Int.add_zero trX

theorem empty_task_residual_zero : (0 : Int) * 0 = 0 := rfl

end MetaLearnInitMap
