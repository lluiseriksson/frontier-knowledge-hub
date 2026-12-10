namespace VirgoIvDwarfSgrStream

theorem plummer_denom_ge_one (r2 rh2 : Int) (hr : 0 <= r2) (hrh : 0 < rh2) :
    rh2 <= rh2 + r2 :=
  Int.le_add_of_nonneg_right hr |> fun h =>
    have _ : 0 < rh2 := hrh
    h

theorem plummer_profile_half_light : (1 : Nat) + 1 * 1 = 2 := rfl

theorem plummer_profile_half_light_sq : (2 : Nat) * 2 = 4 := rfl

theorem mixture_posterior_gt_zero (num den : Int) (hn : 0 < num) (hd : 0 < den) :
    0 < num ∧ 0 < num + den :=
  And.intro hn (Int.add_pos hn hd)

theorem mixture_posterior_lt_one (num den : Int) (hd : 0 < den) :
    num < num + den :=
  Int.lt_add_of_pos_right num hd

theorem plummer_fraction_strict_inc (a b : Int) (ha : 0 < a) (hb : 0 < b) (hab : a < b) :
    a * (1 + b) < b * (1 + a) := by
  rw [Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_one, Int.mul_comm b a]
  exact Int.add_lt_add_right hab (a * b) |> fun h =>
    have _ : 0 < a := ha
    have _ : 0 < b := hb
    h

theorem virgo_sgr_velocity_gap : (1622 : Nat) - 970 = 652 := rfl

theorem virgo_sigma_v_sq_scaled : (37 : Nat) * 37 = 1369 := rfl

theorem virgo_distance_bounds_pos : (560 : Nat) > 39 := Nat.le_add_right 40 520

theorem wolf_mass_scaling_monotone (s1 s2 rh : Int)
    (hs1 : 0 <= s1) (hle : s1 <= s2) (hrh : 0 <= rh) :
    s1 * s1 * rh <= s2 * s2 * rh :=
  Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul hle hle hs1 (Int.le_trans hs1 hle)) hrh

theorem dwarf_vs_cluster_ml_gap : (1000 : Nat) > 2 := Nat.le_add_right 3 997

theorem jacobi_denominator_pos (omega2 phi_rr : Int) (h : phi_rr < omega2) :
    0 < omega2 - phi_rr :=
  Int.sub_pos.mpr h

theorem jacobi_effective_tidal_monotone (o2 p1 p2 : Int) (h : p1 <= p2) :
    o2 - p2 <= o2 - p1 :=
  Int.sub_le_sub_left h o2

theorem rr_lyrae_poisson_intensity_pos (nm pm nf pf : Int)
    (hnm : 0 <= nm) (hpm : 0 <= pm) (hnf : 0 <= nf) (hpf : 0 <= pf) :
    0 <= nm * pm + nf * pf :=
  Int.add_nonneg (Int.mul_nonneg hnm hpm) (Int.mul_nonneg hnf hpf)

theorem metallicity_mean_neg_scale : (-22 : Int) < 0 := by decide

theorem metallicity_spread_positive : (78 : Nat) > 0 := Nat.succ_pos 77

theorem half_light_radius_bounds : (149 : Nat) > 21 := Nat.le_add_right 22 127

theorem surface_brightness_faint_threshold : (306 : Nat) > 250 := Nat.le_add_right 251 55

theorem seven_member_giants_count : (7 : Nat) > 1 := Nat.le_add_right 2 5

theorem virgo_iv_counter_rotation_sep : (97 : Nat) > 37 := Nat.le_add_right 38 59

end VirgoIvDwarfSgrStream
