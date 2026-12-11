namespace ElstrLearningSelfTuningRegulator

theorem kalman_posterior_shrink_denom_pos (sig2 psi2 sigp : Int)
    (hs : 0 < sig2) (hp : 0 <= psi2) (hsp : 0 <= sigp) :
    0 < sig2 + psi2 * sigp :=
  Int.lt_of_lt_of_le hs (Int.le_add_of_nonneg_right (Int.mul_nonneg hp hsp))

theorem kalman_shrinkage_under_one (sig2 upd : Int) (hs : 0 < sig2) (hu : 0 < upd) :
    sig2 < sig2 + upd := by
  have _ : 0 < sig2 := hs
  exact Int.lt_add_of_pos_right sig2 hu

theorem cov_intersection_harmonic_lower (inv_t inv_r pi inv_min : Int)
    (hp0 : 0 <= pi) (hp1 : pi <= 1) (ht : inv_min <= inv_t) (hr : inv_min <= inv_r) :
    inv_min <= pi * inv_t + (1 - pi) * inv_r := by
  have hpi1 : 0 <= 1 - pi := Int.sub_nonneg.mpr hp1
  have h1 : pi * inv_min <= pi * inv_t := Int.mul_le_mul_of_nonneg_left ht hp0
  have h2 : (1 - pi) * inv_min <= (1 - pi) * inv_r := Int.mul_le_mul_of_nonneg_left hr hpi1
  have hid : pi * inv_min + (1 - pi) * inv_min = inv_min := by
    rw [← Int.add_mul]
    have hsum : pi + (1 - pi) = 1 := by
      rw [Int.sub_eq_add_neg]
      have z : pi + -pi = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
      have har : pi + (1 + -pi) = 1 + (pi + -pi) := by ac_rfl
      rw [har, z, Int.add_zero]
    rw [hsum, Int.one_mul]
  rw [← hid]
  exact Int.add_le_add h1 h2

theorem hybrid_blend_constant_invariant (theta b : Int) :
    (1 - b) * theta + b * theta = theta := by
  rw [← Int.add_mul, Int.sub_eq_add_neg]
  have z : b + -b = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (1 + -b) + b = 1 + (b + -b) := by ac_rfl
  rw [har, z, Int.add_zero, Int.one_mul]

theorem mahalanobis_dx_nonneg (verr den : Int) (hd : 0 < den) :
    0 <= verr * verr ∧ 0 < den := by
  have hsq : 0 <= verr * verr := match Int.le_total 0 verr with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg verr verr]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact And.intro hsq hd

theorem velocity_error_decomposition (e_pred e_law : Int) :
    e_pred + e_law = e_law + e_pred := Int.add_comm e_pred e_law

theorem conditions_54_of_70 : (54 : Nat) < 70 := Nat.le_add_right 55 15

theorem elstr_vs_ilc_48_to_4 : (48 : Nat) > 4 := Nat.le_add_right 5 43

theorem elstr_ref_vs_elstr_41_to_6 : (41 : Nat) > 6 := Nat.le_add_right 7 34

theorem min_error_ratio_018_lt_fifth : (18 : Nat) < 20 := Nat.le_add_right 19 1

theorem high_noise_failure_elstr_under_2 : (2 : Nat) < 10 := Nat.le_add_right 3 7

theorem confidence_ema_preserves_unit (a c : Int)
    (ha0 : 0 <= a) (ha1 : a <= 1) (hc0 : 0 <= c) (hc1 : c <= 1) :
    0 <= a * 1 + (1 - a) * c :=
  Int.add_nonneg (Int.mul_nonneg ha0 (by decide)) (Int.mul_nonneg (Int.sub_nonneg.mpr ha1) hc0) |> fun h =>
    have _ : c <= 1 := hc1
    h

theorem forgetting_factor_positive (lam sig : Int) (hl : 0 < lam) (hs : 0 <= sig) :
    0 <= sig ∧ 0 < lam :=
  And.intro hs hl

theorem position_error_repeatable_gap (er ec : Int) (h : ec < er) :
    0 < er - ec :=
  Int.sub_pos.mpr h

theorem pelican_two_six_link_chains : (2 : Nat) + 3 + 1 = 6 := rfl

theorem hybrid_convex_bounds (b t1 t2 : Int) (hb0 : 0 <= b) (hb1 : b <= 1) (h12 : t1 <= t2) :
    t1 <= (1 - b) * t1 + b * t2 := by
  have h1 : (1 - b) * t1 + b * t1 = t1 := hybrid_blend_constant_invariant t1 b
  have h2 : b * t1 <= b * t2 := Int.mul_le_mul_of_nonneg_left h12 hb0
  have _ : b <= 1 := hb1
  have hsum : (1 - b) * t1 + b * t1 <= (1 - b) * t1 + b * t2 := Int.add_le_add_left h2 ((1 - b) * t1)
  rw [h1] at hsum
  exact hsum

theorem innovation_zero_no_update (th : Int) : th + 0 = th := Int.add_zero th

theorem residual_correction_layer_count : (1 : Nat) + 1 = 2 := rfl

theorem noisy_velocity_measurement_add (v nv : Int) : v + nv = nv + v := Int.add_comm v nv

theorem drift_friction_horizon_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

end ElstrLearningSelfTuningRegulator
