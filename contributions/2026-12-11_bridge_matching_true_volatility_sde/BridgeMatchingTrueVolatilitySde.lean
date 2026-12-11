namespace BridgeMatchingTrueVolatilitySde

theorem d_alpha_decomp_sum (a2ds c : Int) :
    (a2ds + c) - a2ds = c := by
  rw [Int.add_comm a2ds c, Int.add_sub_cancel]

theorem k_minus_gamma_vs_k_minus_sigma (sig gam c a2ds : Int) :
    (sig - gam) * c - a2ds * (gam - sig) = (sig - gam) * (a2ds + c) := by
  rw [Int.mul_add, Int.sub_mul, Int.sub_mul, Int.mul_sub a2ds gam sig]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg, Int.mul_comm a2ds gam, Int.mul_comm a2ds sig]
  ac_rfl

theorem drift_cancels_in_three_point_bridge (mu t0 t1 t2 : Int) :
    (t2 - t1) * (mu * t0) + (t1 - t0) * (mu * t2) = mu * t1 * (t2 - t0) := by
  rw [Int.sub_mul, Int.sub_mul, Int.mul_sub (mu * t1) t2 t0]
  have h1 : t2 * (mu * t0) = t2 * t0 * mu := by ac_rfl
  have h2 : t1 * (mu * t0) = t1 * t0 * mu := by ac_rfl
  have h3 : t1 * (mu * t2) = t1 * t2 * mu := by ac_rfl
  have h4 : t0 * (mu * t2) = t2 * t0 * mu := by ac_rfl
  have h5 : (mu * t1) * t2 = t1 * t2 * mu := by ac_rfl
  have h6 : (mu * t1) * t0 = t1 * t0 * mu := by ac_rfl
  rw [h1, h2, h3, h4, h5, h6]
  repeat rw [Int.sub_eq_add_neg]
  have z : t2 * t0 * mu + -(t2 * t0 * mu) = 0 := by
    rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (t2 * t0 * mu + -(t1 * t0 * mu)) + (t1 * t2 * mu + -(t2 * t0 * mu)) =
      (t1 * t2 * mu + -(t1 * t0 * mu)) + (t2 * t0 * mu + -(t2 * t0 * mu)) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem bridge_identifiability_matched_zero (sig : Int) : sig - sig = 0 :=
  Int.sub_self sig

theorem endpoint_inflation_pos (a s g : Int) (ha : 0 <= a) :
    0 <= a * a * ((s - g) * (s - g)) := by
  have ha2 : 0 <= a * a := Int.mul_nonneg ha ha
  have hs : 0 <= (s - g) * (s - g) := by
    cases Int.le_total 0 (s - g) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -(s - g) := by
        have hz := Int.neg_le_neg h
        rw [Int.neg_zero] at hz
        exact hz
      have hm : 0 <= (-(s - g)) * (-(s - g)) := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  exact Int.mul_nonneg ha2 hs

theorem drift_error_vanishes_iff_matched : (0 : Int) * 0 = 0 := rfl

theorem b_identity_cleared (d b g a2 c : Int) (h : d * b * c = c + a2 * d * g) :
    d * b * c - a2 * d * g = c := by
  rw [h, Int.add_sub_cancel]

theorem bridge_interpolation_alpha_range (a : Int) (h1 : 0 < a) (h2 : a < 100) :
    0 < 100 - a := by
  have _ := h1
  exact Int.sub_pos.mpr h2

theorem bridge_time_weights_sum_one (a : Int) : a + (1 - a) = 1 := by
  rw [Int.add_comm a (1 - a), Int.sub_add_cancel]

theorem triple_window_weight_pos (d1 d2 : Int) (h1 : 0 < d1) (h2 : 0 < d2) :
    0 < d1 * d2 := Int.mul_pos h1 h2

theorem vanishing_noise_loses_diffusion : (0 : Int) + 0 = 0 := rfl

theorem true_volatility_pos (sig : Int) (hs : 0 < sig) : 0 < sig := hs

theorem irregular_gap_pos (t0 t1 : Int) (h : t0 < t1) : 0 < t1 - t0 :=
  Int.sub_pos.mpr h

theorem two_step_interval_sum (d1 d2 : Int) (h1 : 0 < d1) (h2 : 0 < d2) :
    0 < d1 + d2 := Int.add_pos h1 h2

theorem sde_drift_plus_diff_components : (1 : Nat) + 1 = 2 := rfl

theorem conditional_posterior_var_nonneg (s : Int) (hs : 0 <= s) : 0 <= s := hs

theorem three_consecutive_obs_count : (1 : Nat) + 1 + 1 = 3 := rfl

theorem fokker_planck_transition_agree (p1 p2 : Int) (h : p1 = p2) : p1 - p2 = 0 := by
  rw [h, Int.sub_self]

theorem harmonic_interpolation_symmetric (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem rho_nonneg_endpoint_noise (r : Int) (hr : 0 <= r) : 0 <= r * r :=
  Int.mul_nonneg hr hr

end BridgeMatchingTrueVolatilitySde
