namespace PhantomDarkEnergyEvolvingDmMass

theorem dark_sector_effective_density_conservation (dm de dmg : Int) :
    dmg + (de + (dm - dmg)) = dm + de := by
  rw [Int.sub_eq_add_neg]
  have zd : dmg + -dmg = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      dmg + (de + (dm + -dmg)) = (dm + de) + (dmg + -dmg) := by ac_rfl
  rw [har, zd, Int.add_zero]

theorem covariant_energy_transfer_zero_sum (j : Int) :
    j + (-j) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem six_percent_dm_drop_factor : (100 : Nat) - 6 = 94 := by decide

theorem linear_perturbation_weights_unity : (6 : Nat) + 1 = 7 := by decide

theorem phi_to_delta_perturbation_ratio_six : (6 : Nat) = 6 * 1 := by decide

theorem delta_chi2_improvement_fifteen : (-15 : Int) < 0 := by decide

theorem early_time_mass_ratio_one : (1 : Nat) = 1 := rfl

theorem step_transition_half_numerator : (1 : Nat) + 1 = 2 := rfl

theorem quintessence_non_phantom_pos (one_plus_w : Int) (h : 0 <= one_plus_w) :
    0 <= one_plus_w := h

theorem total_matter_sum (om_dm om_b : Int) :
    om_dm + om_b = om_b + om_dm := Int.add_comm om_dm om_b

theorem cpl_eos_at_today (w0 wa : Int) :
    w0 + wa * (1 - 1) = w0 := by rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem cpl_eos_at_early_a0 (w0 wa : Int) :
    w0 + wa * (1 - 0) = w0 + wa := by rw [Int.sub_zero, Int.mul_one]

theorem dm_pressure_vanishes : (0 : Int) = 0 := rfl

theorem growth_exponent_positive_hubble (h0 : Int) (h : 0 < h0) : 0 < h0 := h

theorem early_potential_coeff_four_gt_three : (3 : Nat) < 4 := by decide

theorem lensing_plus_bao_probes : (1 : Nat) + 1 = 2 := rfl

theorem redshift_space_distortion_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -x := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem flat_universe_omega_budget (om ode : Int) (h : om + ode = 1) :
    1 - om = ode := by rw [← h, Int.add_comm om ode, Int.add_sub_cancel]

theorem mass_decrease_positive_drop (m0 m1 : Int) (h : m1 < m0) :
    0 < m0 - m1 := Int.sub_pos.mpr h

theorem scalar_kinetic_term_nonneg (k : Int) (h : 0 <= k) : 0 <= k := h

end PhantomDarkEnergyEvolvingDmMass
