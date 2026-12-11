namespace OrdinalMixedEivGp

theorem stick_breaking_pair_mass_conserved (t v : Int) :
    t * v + t * (1 - v) = t := by
  rw [← Int.mul_add]
  have h1 : v + (1 - v) = 1 := by
    rw [Int.sub_eq_add_neg]
    have z : v + -v = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : v + (1 + -v) = 1 + (v + -v) := by ac_rfl
    rw [har, z, Int.add_zero]
  rw [h1, Int.mul_one]

theorem threshold_interval_affine_equiv (l h b tv : Int)
    (hlo : l < b + tv) (hhi : b + tv < h) :
    l - b < tv ∧ tv < h - b := by
  refine And.intro ?_ ?_
  · have hs : tv - (l - b) = (b + tv) - l := by
      repeat rw [Int.sub_eq_add_neg]
      rw [Int.neg_add, Int.neg_neg]
      ac_rfl
    exact Int.sub_pos.mp (by rw [hs]; exact Int.sub_pos.mpr hlo)
  · have hs : (h - b) - tv = h - (b + tv) := by
      repeat rw [Int.sub_eq_add_neg]
      rw [Int.neg_add]
      ac_rfl
    exact Int.sub_pos.mp (by rw [hs]; exact Int.sub_pos.mpr hhi)

theorem schur_complement_contraction (kstar red : Int) (hr : 0 <= red) :
    kstar - red <= kstar := by
  have hsub : kstar - (kstar - red) = red := by
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have z : kstar + -kstar = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : kstar + (-kstar + red) = (kstar + -kstar) + red := by ac_rfl
    rw [har, z, Int.zero_add]
  exact Int.sub_nonneg.mp (by rw [hsub]; exact hr)

theorem surface_l2_l4_comparison (s d l4sq : Int) (hd : 0 <= d) (hl : 0 <= l4sq) :
    s * (d * d) <= s * (d * d) + l4sq * d :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg hl hd)

theorem beta_13_3_mean_below_one : (13 : Nat) < 13 + 3 := Nat.lt_add_of_pos_right (Nat.succ_pos 2)

theorem gp_predictive_variance_add (v_latent v_noise : Int)
    (h1 : 0 <= v_latent) (h2 : 0 <= v_noise) :
    0 <= v_latent + v_noise := Int.add_nonneg h1 h2

theorem ess_proposal_norm_preserved_pyth (c s v1 v2 : Int) (hcs : c * c + s * s = 1) :
    (c * v1 - s * v2) * (c * v1 - s * v2) + (s * v1 + c * v2) * (s * v1 + c * v2) =
      v1 * v1 + v2 * v2 := by
  have h1 : (c * v1 - s * v2) * (c * v1 - s * v2) =
      c * v1 * (c * v1) - 2 * (c * s * v1 * v2) + s * v2 * (s * v2) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hm1 : (c * v1) * (s * v2) = c * s * v1 * v2 := by ac_rfl
    have hm2 : (s * v2) * (c * v1) = c * s * v1 * v2 := by ac_rfl
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg, hm1, hm2]
    have hneg : -(c * s * v1 * v2) + -(c * s * v1 * v2) = -(2 * (c * s * v1 * v2)) := by
      rw [← Int.neg_add, ← Int.two_mul]
    have har : (c * v1 * (c * v1) + -(c * s * v1 * v2)) + (-(c * s * v1 * v2) + s * v2 * (s * v2)) =
        c * v1 * (c * v1) + (-(c * s * v1 * v2) + -(c * s * v1 * v2)) + s * v2 * (s * v2) := by ac_rfl
    rw [har, hneg]
  have h2 : (s * v1 + c * v2) * (s * v1 + c * v2) =
      s * v1 * (s * v1) + 2 * (c * s * v1 * v2) + c * v2 * (c * v2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hm1 : (s * v1) * (c * v2) = c * s * v1 * v2 := by ac_rfl
    have hm2 : (c * v2) * (s * v1) = c * s * v1 * v2 := by ac_rfl
    have ha : (s * v1 * (s * v1) + s * v1 * (c * v2)) + (c * v2 * (s * v1) + c * v2 * (c * v2)) =
        s * v1 * (s * v1) + (s * v1 * (c * v2) + c * v2 * (s * v1)) + c * v2 * (c * v2) := by ac_rfl
    rw [ha, hm1, hm2, ← Int.two_mul]
  rw [h1, h2, Int.sub_eq_add_neg]
  have z : -(2 * (c * s * v1 * v2)) + 2 * (c * s * v1 * v2) = 0 := by
    rw [Int.add_comm (-(2 * (c * s * v1 * v2))), ← Int.sub_eq_add_neg, Int.sub_self]
  have hcomb : (c * v1 * (c * v1) + -(2 * (c * s * v1 * v2)) + s * v2 * (s * v2)) +
      (s * v1 * (s * v1) + 2 * (c * s * v1 * v2) + c * v2 * (c * v2)) =
      (c * v1 * (c * v1) + s * v1 * (s * v1)) + (c * v2 * (c * v2) + s * v2 * (s * v2)) +
        (-(2 * (c * s * v1 * v2)) + 2 * (c * s * v1 * v2)) := by ac_rfl
  have hv1 : c * v1 * (c * v1) + s * v1 * (s * v1) = (c * c + s * s) * (v1 * v1) := by
    rw [Int.add_mul]
    have ha : c * v1 * (c * v1) = c * c * (v1 * v1) := by ac_rfl
    have hb : s * v1 * (s * v1) = s * s * (v1 * v1) := by ac_rfl
    rw [ha, hb]
  have hv2 : c * v2 * (c * v2) + s * v2 * (s * v2) = (c * c + s * s) * (v2 * v2) := by
    rw [Int.add_mul]
    have ha : c * v2 * (c * v2) = c * c * (v2 * v2) := by ac_rfl
    have hb : s * v2 * (s * v2) = s * s * (v2 * v2) := by ac_rfl
    rw [ha, hb]
  rw [hcomb, z, Int.add_zero, hv1, hv2, hcs, Int.one_mul, Int.one_mul]

theorem ordinal_level_ordering (t1 t2 t3 : Int) (h1 : t1 < t2) (h2 : t2 < t3) :
    t1 < t3 := Int.lt_trans h1 h2

theorem linear_calibration_offset_shift (u a d : Int) : (a + d * u) - a = d * u := by
  rw [Int.sub_eq_add_neg]
  have z : a + -a = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (a + d * u) + -a = d * u + (a + -a) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem integrated_surface_weight_sum (w1 w2 : Int) (h : w1 + w2 = 1) :
    w2 + w1 = 1 := by rw [Int.add_comm, h]

theorem imputed_latent_error_nonneg (u uhat : Int) :
    0 <= (u - uhat) * (u - uhat) :=
  match Int.le_total 0 (u - uhat) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (u - uhat) (u - uhat)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem mixture_avg_pos_weights (l : Nat) (hl : 0 < l) : 0 < l := hl

theorem identical_grade_means_diff_zero (m : Int) : m - m = 0 := Int.sub_self m

theorem kernel_diag_dominates_offdiag (d off : Int) (h : off <= d) :
    0 <= d - off := Int.sub_nonneg.mpr h

theorem posterior_hellinger_bound_double (de : Int) (h : 0 <= de) :
    0 <= 2 * de := Int.mul_nonneg (by decide) h

theorem eiv_measurement_noise_nonneg (sig : Int) : 0 <= sig * sig :=
  match Int.le_total 0 sig with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg sig sig]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem continuous_covariates_plus_ordinal (p q : Nat) : p + q = q + p := Nat.add_comm p q

theorem grid_interpolation_count_pos (ng : Nat) (h : 0 < ng) : 0 < ng := h

theorem precision_gain_when_smooth (mse_base mse_eiv : Int) (h : mse_eiv < mse_base) :
    0 < mse_base - mse_eiv := Int.sub_pos.mpr h

theorem ess_accept_log_lower_bound (lh_old lh_new la : Int) (h : lh_old + la <= lh_new) :
    0 <= lh_new - (lh_old + la) := Int.sub_nonneg.mpr h

end OrdinalMixedEivGp
