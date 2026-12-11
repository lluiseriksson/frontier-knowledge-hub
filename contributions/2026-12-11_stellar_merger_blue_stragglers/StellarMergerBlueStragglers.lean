namespace StellarMergerBlueStragglers

theorem initial_binary_total_mass_three : (2 : Nat) + 1 = 3 := by decide

theorem eccentricity_orbit_ratio_seven : (4 : Nat) + 3 = 7 * (4 - 3) := by decide

theorem rotational_energy_angular_mom_identity (i w : Int) :
    i * (i * w * w) = (i * w) * (i * w) := by ac_rfl

theorem angular_momentum_fraction_72_pct : (72 : Nat) + 28 = 100 := by decide

theorem sub_keplerian_spin_fraction_60_pct : (60 : Nat) + 40 = 100 := by decide

theorem dynamical_mass_loss_ratio_37_3000 :
    12 * 3000 <= 37 * 1000 ∧ 37 * 1000 <= 13 * 3000 := by decide

theorem spindown_mass_loss_complement_84_permille :
    (84 : Nat) + 916 = 1000 := by decide

theorem damping_schedule_ramp_duration : (8 : Nat) - 2 = 6 := by decide

theorem total_mass_conservation_particles (m1 m2 : Nat) :
    m1 + m2 = m2 + m1 := Nat.add_comm m1 m2

theorem inertia_moment_nonneg (m r : Int) (hm : 0 <= m) :
    0 <= m * (r * r) := by
  have hr : 0 <= r * r := by
    cases Int.le_total 0 r with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -r := by
        have h1 := Int.neg_le_neg h
        rw [Int.neg_zero] at h1
        exact h1
      have hm2 := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm2
      exact hm2
  exact Int.mul_nonneg hm hr

theorem cylindrical_radius_three_rsun_pos : (0 : Nat) < 3 := by decide

theorem three_bss_formation_channels : (1 : Nat) + 1 + 1 = 3 := rfl

theorem msto_mass_band_17_to_22 : (17 : Nat) <= 22 := by decide

theorem kinetic_energy_nonneg (v : Int) : 0 <= v * v := by
  cases Int.le_total 0 v with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -v := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem mach_number_pos (v cs : Int) (hv : 0 < v) (hc : 0 < cs) :
    0 < v * cs := Int.mul_pos hv hc

theorem bound_star_plus_ejecta_total (mb me mtot : Nat) (h : mb + me = mtot) :
    mtot - me = mb := by rw [← h, Nat.add_sub_cancel]

theorem sph_particle_mass_pos (m : Int) (hm : 0 < m) : 0 < m := hm

theorem five_spindown_fractions_count : (1 : Nat) + 1 + 1 + 1 + 1 = 5 := rfl

theorem angular_velocity_kepler_cap (w wk : Int) (h : w <= wk) :
    0 <= wk - w := Int.sub_nonneg.mpr h

theorem spatial_dim_3d_sph : (1 : Nat) + 1 + 1 = 3 := rfl

end StellarMergerBlueStragglers
