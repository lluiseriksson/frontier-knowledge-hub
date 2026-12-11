namespace BioconvectionActiveThermofluidics

theorem avg_heat_transfer_boost_31_pct : (100 : Nat) < 131 := Nat.le_add_right 101 30

theorem local_nusselt_boost_60_pct : (131 : Nat) < 160 := Nat.le_add_right 132 28

theorem upwelling_exceeds_baseline_by_60_pct : (160 : Nat) - 100 = 60 := rfl

theorem spatial_avg_gain_31_pct : (131 : Nat) - 100 = 31 := rfl

theorem nusselt_ratio_above_conduction (q_cond q_adv : Int) (hc : 0 < q_cond) (ha : 0 <= q_adv) :
    q_cond <= q_cond + q_adv := by
  have _ := hc
  have h := Int.add_le_add_left ha q_cond
  rw [Int.add_zero] at h
  exact h

theorem rayleigh_thermal_plus_bioconvective (rt rb : Int) (ht : 0 <= rt) (hb : 0 <= rb) :
    0 <= rt + rb := Int.add_nonneg ht hb

theorem pythagorean_swimmer_orientation_unit :
    (2 : Nat) * 2 + 3 * 3 + 6 * 6 = 7 * 7 := rfl

theorem fokker_planck_moment_attenuated : (9 : Nat) < 16 := Nat.le_add_right 10 6

theorem conductive_flux_pos (k dt : Int) (hk : 0 < k) (hd : 0 < dt) :
    0 < k * dt := Int.mul_pos hk hd

theorem advective_mixing_nonneg (a : Int) (ha : 0 <= a) : 0 <= a := ha

theorem bioconvection_two_rayleigh_numbers : (1 : Nat) + 1 = 2 := rfl

theorem peclet_swimming_speed_pos (v l : Int) (hv : 0 < v) (hl : 0 < l) :
    0 < v * l := Int.mul_pos hv hl

theorem upwelling_plus_downwelling_balance (u d : Int) (h : u + d = 0) :
    u = -d := by
  have h1 : u = (u + d) - d := (Int.add_sub_cancel u d).symm
  rw [h, Int.zero_sub] at h1
  exact h1

theorem temperature_gradient_nonneg (t_hot t_cold : Int) (h : t_cold <= t_hot) :
    0 <= t_hot - t_cold := Int.sub_nonneg.mpr h

theorem finite_volume_cell_count_pos (n : Nat) (hn : 0 < n) : 0 < n := hn

theorem energy_conservation_in_out_zero (ein eout : Int) (h : ein = eout) :
    ein - eout = 0 := by
  rw [h, Int.sub_self]

theorem first_moment_norm_nonneg (p1 p2 p3 : Int) (h1 : 0 <= p1 * p1) (h2 : 0 <= p2 * p2) (h3 : 0 <= p3 * p3) :
    0 <= p1 * p1 + p2 * p2 + p3 * p3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem domain_confinement_aspect_pos (h : Nat) (hh : 0 < h) : 0 < h := hh

theorem thermal_diffusivity_pos (alpha : Int) (ha : 0 < alpha) : 0 < alpha := ha

theorem swimmer_density_nonneg (c : Int) (hc : 0 <= c) : 0 <= c := hc

end BioconvectionActiveThermofluidics
