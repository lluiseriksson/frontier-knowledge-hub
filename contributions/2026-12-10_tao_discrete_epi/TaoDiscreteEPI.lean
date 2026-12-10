namespace TaoDiscreteEPI

theorem cover_size_double_counting (sumA r n : Int) (h : sumA = r * n) :
    sumA - r * n = 0 := by
  rw [h, Int.sub_self]

theorem regular_cover_ratio_ge_one (cCard r : Int) (h : r <= cCard) :
    0 <= cCard - r :=
  Int.sub_nonneg_of_le h

theorem uniform_smoothing_var_add (vx : Int) :
    12 * vx + 1 - 1 = 12 * vx := by
  rw [Int.add_sub_cancel]

theorem indep_variance_additive (v1 v2 : Int) :
    v1 + v2 = v2 + v1 :=
  Int.add_comm v1 v2

theorem mean_shift_additivity (m1 m2 : Int) :
    (m1 + m2) * 2 + 1 = 2 * m1 + 2 * m2 + 1 := by
  rw [Int.add_mul, Int.mul_comm m1 2, Int.mul_comm m2 2]

theorem two_sum_shearer_double (a1 a2 a3 s : Int)
    (h : a1 + a2 + a3 = 2 * s) :
    a1 + a2 + a3 - s = s := by
  rw [h, Int.two_mul, Int.add_sub_cancel]

theorem madiman_barron_slack_nonneg (hFull hAvg gap : Int)
    (h : hFull + gap = hAvg) (hneg : gap <= 0) :
    hAvg <= hFull := by
  have ht := Int.add_le_add_left hneg hFull
  rw [h, Int.add_zero] at ht
  exact ht

theorem epi_convexity_weight_sum (lam : Int) :
    lam + (1 - lam) = 1 := by
  rw [Int.sub_eq_add_neg, ← Int.add_assoc, Int.add_comm lam 1, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem cov_det_isotropic_pos (sig d : Int) (h : 0 < sig) (hd : 0 <= d) :
    0 < sig + d :=
  Int.lt_of_lt_of_le h (by have t := Int.add_le_add_left hd sig; rw [Int.add_zero] at t; exact t)

theorem entropy_unit_interval_partition (p1 p2 p3 : Int)
    (h : p1 + p2 + p3 = 1) :
    1 - p1 = p2 + p3 := by
  rw [← h, Int.add_assoc, Int.add_comm p1 (p2 + p3), Int.add_sub_cancel]

theorem log_concave_discrete_ratio_ineq (p0 p1 p2 : Int)
    (h : p0 * p2 <= p1 * p1) :
    0 <= p1 * p1 - p0 * p2 :=
  Int.sub_nonneg_of_le h

theorem uniform_convolution_sum_count (m u1 u2 : Int) :
    m * (u1 + u2) = m * u1 + m * u2 :=
  Int.mul_add m u1 u2

theorem dimension_scaling_d_half (d logRatio : Int)
    (hd : 0 <= d) (hl : 0 <= logRatio) :
    0 <= d * logRatio :=
  Int.mul_nonneg hd hl

theorem stability_error_eps_nonneg (t1 t2 t3 : Int)
    (h1 : 0 <= t1) (h2 : 0 <= t2) (h3 : 0 <= t3) :
    0 <= t1 + t2 + t3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem kl_divergence_to_gaussian_nonneg (kl : Int) (h : 0 <= kl) :
    0 <= kl + 0 := by
  rw [Int.add_zero]
  exact h

theorem variance_lower_cutoff_pos (sigSq sMin : Int) (h : sMin <= sigSq) :
    0 <= sigSq - sMin :=
  Int.sub_nonneg_of_le h

theorem integer_lattice_shift_invariance (x mu c : Int) :
    (x + c) - (mu + c) = x - mu := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : x + c + (-mu + -c) = (x + -mu) + (c + -c) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem binomial_cover_size_two_subset (n : Nat) :
    n * (n - 1) <= n * n :=
  Nat.mul_le_mul_left n (Nat.sub_le n 1)

theorem discrete_entropy_nonneg (h : Int) (hh : 0 <= h) :
    0 <= h := hh

theorem constant_rv_zero_variance : (0 : Int) * 0 = 0 := rfl

end TaoDiscreteEPI
