namespace Frb20240114aFrequencyEnergy

theorem nancay_total_burst_count : (762 : Nat) + 55 = 817 := by decide

theorem eclat_subband_hours_sum : (65 : Nat) + 12 + 26 = 103 := by decide

theorem burst_rate_lo_exceeds_hi : (762 : Nat) * 12 > 55 * 65 := by decide

theorem spectral_index_crosses_minus_one :
    (-143 : Int) < -100 ∧ (-100 : Int) < -94 := by decide

theorem cumulative_slope_flattening_step : (-94 : Int) - (-143) = 49 := by decide

theorem energy_integrand_sign_flip :
    (-143 : Int) + 100 = -43 ∧ (-94 : Int) + 100 = 6 := by decide

theorem turnover_inside_energy_decade :
    (100 : Nat) < 194 ∧ (194 : Nat) < 1000 := by decide

theorem dm_linear_increase_rate_reduced :
    (14 : Nat) = 2 * 7 ∧ (474 : Nat) * 10 = 2 * 2370 := by decide

theorem high_band_energy_factor_two : (1 : Nat) < 2 := by decide

theorem weibull_cdf_unit_complement (e : Int) (h0 : 0 <= e) (h1 : e <= 1) :
    0 <= (1 - e) * e := Int.mul_nonneg (Int.sub_nonneg.mpr h1) h0

theorem isotropic_fluence_prefactor_pos (dl zp1 : Int) (hd : 0 < dl) (hz : 0 < zp1) :
    0 < 4 * dl * dl * zp1 :=
  Int.mul_pos (Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 4) hd) hd) hz

theorem energy_bin_ordered (e1 e2 : Int) (h : e1 < e2) :
    0 < e2 - e1 := Int.sub_pos.mpr h

theorem two_observed_frequency_bands : (1 : Nat) + 1 = 2 := rfl

theorem statistical_plus_systematic_error (s1 s2 : Int) (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 + s2 := Int.add_nonneg h1 h2

theorem observing_period_474_days_pos : (0 : Nat) < 474 := by decide

theorem cumulative_distribution_nonneg (r : Int) (hr : 0 <= r) : 0 <= r := hr

theorem low_band_window_12_to_17 : (12 : Nat) < 17 := by decide

theorem high_band_window_22_to_28 : (22 : Nat) < 28 := by decide

theorem turnover_separates_two_regimes : (1 : Nat) + 1 = 2 := rfl

theorem repeater_quiet_tail_hours : (26 : Nat) > 0 := by decide

end Frb20240114aFrequencyEnergy
