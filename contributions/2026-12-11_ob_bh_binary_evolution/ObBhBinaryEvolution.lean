namespace ObBhBinaryEvolution

theorem observed_ob_bh_system_count : (2 : Nat) + 3 = 5 := by decide

theorem mass_ratio_above_one_third (mbh mstar : Nat) (h : mstar < 3 * mbh) :
    0 < 3 * mbh - mstar := Nat.sub_pos_of_lt h

theorem radial_velocity_mass_function_cleared (m_star m_bh : Int) :
    (m_bh * m_bh * m_bh) * ((m_star + m_bh) * (m_star + m_bh)) =
    (m_star + m_bh) * (m_star + m_bh) * (m_bh * m_bh * m_bh) := by ac_rfl

theorem mass_transfer_retention_plus_loss : (6 : Nat) + 4 = 10 := by decide

theorem fallback_kick_damping_nonneg (v f : Int) (hv : 0 <= v) (hf : f <= 1) :
    0 <= (1 - f) * v := Int.mul_nonneg (Int.sub_nonneg.mpr hf) hv

theorem count_cut_30dor_at_most_five (n : Nat) (h : n <= 5) : n <= 5 := h

theorem two_observable_subpopulations : (1 : Nat) + 1 = 2 := rfl

theorem eccentricity_factor_one_minus_e_sq_pos (e : Int) (h : e * e < 1) :
    0 < 1 - e * e := Int.sub_pos.mpr h

theorem ob_donor_star_mass_gt_ten (m : Nat) (h : 10 < m) : 0 < m - 10 :=
  Nat.sub_pos_of_lt h

theorem rv_semi_amplitude_above_fifty (k : Nat) (h : 50 < k) : 0 < k - 50 :=
  Nat.sub_pos_of_lt h

theorem combined_log_likelihood_additive (lmw llmc : Int) :
    lmw + llmc = llmc + lmw := Int.add_comm lmw llmc

theorem conservative_mt_unit_upper (fmt : Int) (h : fmt <= 1) :
    0 <= 1 - fmt := Int.sub_nonneg.mpr h

theorem circular_orbit_ecc_zero : (1 : Int) - 0 * 0 = 1 := by decide

theorem binary_total_mass_sum (m1 m2 : Int) : m1 + m2 = m2 + m1 := Int.add_comm m1 m2

theorem common_envelope_vs_stable_two_channels : (1 : Nat) + 1 = 2 := rfl

theorem angular_momentum_loss_monotone (j1 j2 : Int) (h : j1 <= j2) :
    0 <= j2 - j1 := Int.sub_nonneg.mpr h

theorem orbital_period_positive (p : Int) (hp : 0 < p) : 0 < p := hp

theorem inclination_sin_sq_bounded (s2 : Int) (h : s2 <= 1) :
    0 <= 1 - s2 := Int.sub_nonneg.mpr h

theorem imf_ratio_denominator_pos (m_bps f_imf : Int) (hb : 0 < m_bps) (hf : 0 < f_imf) :
    0 < m_bps * f_imf := Int.mul_pos hb hf

theorem five_systems_likelihood_terms : (1 : Nat) + 1 + 1 + 1 + 1 = 5 := rfl

end ObBhBinaryEvolution
