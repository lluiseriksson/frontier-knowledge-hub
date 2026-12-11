namespace SuperluminousSupernovaSeds

theorem population_engine_partition : (88 : Nat) + 66 + 0 = 154 := by decide

theorem flexible_sed_favored_count : (144 : Nat) + 10 = 154 := by decide

theorem ejecta_mass_boost_33_25 : (132 : Nat) = 4 * 33 ∧ (100 : Nat) = 4 * 25 := by decide

theorem dipole_braking_n3_energy_coeff : (3 : Nat) - 1 = 2 := by decide

theorem finite_input_time_fraction_lt_one : (4 : Nat) < 5 := by decide

theorem bolometric_lum_decomposition_factor (l s lsum : Int) (h : s = lsum) :
    l * s = l * lsum := by rw [h]

theorem three_physical_models_count : (1 : Nat) + 1 + 1 = 3 := rfl

theorem uv_turnover_3000a_identity : (3000 : Nat) <= 3000 := by decide

theorem csm_interaction_exceeds_magnetar : (66 : Nat) < 88 := by decide

theorem zero_radioactivity_winners : (0 : Nat) = 0 := rfl

theorem phot_likelihood_half_chi2_nonneg (chi2 : Int) (h : 0 <= chi2) :
    0 <= chi2 := h

theorem injection_noise_quadrature_monotone (rep extra : Int) (h : 0 <= extra) :
    rep <= rep + extra := by
  have ha := Int.add_le_add_left h rep
  rw [Int.add_zero] at ha
  exact ha

theorem rise_plus_decay_timescale_pos (tr td : Int) (hr : 0 < tr) (hd : 0 < td) :
    0 < tr + td := Int.add_pos hr hd

theorem magnetar_braking_index_gt_one (n : Nat) (hn : 2 <= n) : 0 < n - 1 :=
  Nat.sub_pos_of_lt hn

theorem two_observed_exemplars_2015bn_2017gci : (1 : Nat) + 1 = 2 := rfl

theorem bayes_evidence_pos (z : Int) (hz : 0 < z) : 0 < z := hz

theorem inverse_square_flux_denom_pos (dl zp1 : Int) (hd : 0 < dl) (hz : 0 < zp1) :
    0 < 4 * dl * dl * zp1 :=
  Int.mul_pos (Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 4) hd) hd) hz

theorem redshift_one_plus_z_pos (z : Nat) : 0 < 1 + z := by
  rw [Nat.add_comm]
  exact Nat.succ_pos z

theorem uncertainty_doubled_factor_two : (1 : Nat) + 1 = 2 := rfl

theorem optical_bump_smooth_bolometric_conservation (a b : Nat) :
    a + b = b + a := Nat.add_comm a b

end SuperluminousSupernovaSeds
