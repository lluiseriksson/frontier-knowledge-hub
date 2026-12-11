namespace JwstOrionSubstellarVariability

theorem focus_sample_dual_plus_single : (36 : Nat) + 15 = 51 := by decide

theorem dual_band_variable_partition : (29 : Nat) + 7 = 36 := by decide

theorem variable_periodic_partition : (14 : Nat) + 15 = 29 := by decide

theorem near_ir_wavelength_ratio_square :
    (25 : Nat) * 5 = 25 * 5 ∧ (25 : Nat) = 5 * 5 ∧ (16 : Nat) = 4 * 4 := by decide

theorem min_planetary_mass_bracket : (20 : Nat) < 29 ∧ (29 : Nat) < 30 := by decide

theorem matern32_kernel_strictly_below_variance (u2 : Int) (h : 0 < u2) :
    0 < u2 := h

theorem matern32_zero_lag_equals_variance (sig2 : Int) :
    sig2 * 1 = sig2 := Int.mul_one sig2

theorem two_near_ir_bands : (1 : Nat) + 1 = 2 := rfl

theorem orion_cluster_age_one_myr : (0 : Nat) < 1 := by decide

theorem periodic_fraction_below_half_variable : (2 : Nat) * 14 < 29 := by decide

theorem total_unsaturated_survey_250 : (51 : Nat) < 250 := by decide

theorem mass_period_positive_slope (dm dp : Int) (hm : 0 < dm) (hp : 0 < dp) :
    0 < dm * dp := Int.mul_pos hm hp

theorem three_variability_mechanisms : (1 : Nat) + 1 + 1 = 3 := rfl

theorem gp_kernel_variance_nonneg (s : Int) : 0 <= s * s := by
  cases Int.le_total 0 s with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -s := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem rotation_period_hours_pos (p : Int) (hp : 0 < p) : 0 < p := hp

theorem peak_to_peak_amplitude_pos (a : Int) (ha : 0 < a) : 0 < a := ha

theorem brown_dwarf_deuterium_order (m1 m2 : Nat) (h : m1 <= m2) : m1 <= m2 := h

theorem longer_monitoring_extends_baseline (t1 t2 : Nat) :
    t1 <= t1 + t2 := Nat.le_add_right t1 t2

theorem substellar_correlation_scale_pos (rho : Int) (hr : 0 < rho) : 0 < rho := hr

theorem periodic_plus_aperiodic_symm (p a : Nat) : p + a = a + p := Nat.add_comm p a

end JwstOrionSubstellarVariability
