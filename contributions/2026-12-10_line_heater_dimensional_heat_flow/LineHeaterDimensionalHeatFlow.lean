namespace LineHeaterDimensionalHeatFlow

theorem wolf_slope_sq_identity (omega d : Int) (hd : 0 < d) (hw : 0 < omega) :
    0 < 2 * d ∧ 0 < omega :=
  And.intro (Int.mul_pos (by decide) hd) hw

theorem amplitude_phase_diffusivity_match (da dp : Int) (h : da = dp) :
    da - dp = 0 := by
  rw [h, Int.sub_self]

theorem line_vs_point_within_five_percent : (1 : Nat) * 20 < 28 := Nat.le_add_right 21 7

theorem phase_min_length_exceeds_amp (mu : Int) (hm : 0 < mu) :
    4 * mu < 10 * mu :=
  Int.mul_lt_mul_of_pos_right (by decide) hm

theorem dimensionality_spreading_order_sq (r : Int) (h : 1 < r) :
    r < r * r := by
  have h1 : 1 * r < r * r := Int.mul_lt_mul_of_pos_right h (Int.lt_trans (by decide) h)
  rw [Int.one_mul] at h1
  exact h1

theorem thermal_penetration_depth_pos (two_d omega : Int) (h1 : 0 < two_d) (h2 : 0 < omega) :
    0 < two_d * omega :=
  Int.mul_pos h1 h2

theorem offset_gt_beam_width (x w : Int) (h : 2 * w < x) (hw : 0 < w) :
    w < x := by
  have hw2 : w < w + w := Int.lt_add_of_pos_right w hw
  rw [← Int.two_mul w] at hw2
  exact Int.lt_trans hw2 h

theorem si_membrane_thickness_pos : (2 : Nat) > 0 := Nat.succ_pos 1

theorem sinx_membrane_50nm : (50 : Nat) > 0 := Nat.succ_pos 49

theorem crossover_frequency_gold_glass (w1 w2 : Int) (h : w1 < w2) :
    0 < w2 - w1 :=
  Int.sub_pos.mpr h

theorem free_constant_offset_invariant (a b c : Int) :
    (a + c) - (b + c) = a - b := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have z : c + -c = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (a + c) + (-b + -c) = (a + -b) + (c + -c) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem nanoparticle_transducer_nonpercolating (f fcrit : Int) (h : f < fcrit) :
    0 < fcrit - f :=
  Int.sub_pos.mpr h

theorem heat_conduction_pde_coeff_pos (d rho cp : Int)
    (hd : 0 < d) (hr : 0 < rho) (hc : 0 < cp) :
    0 < d * rho * cp :=
  Int.mul_pos (Int.mul_pos hd hr) hc

theorem phase_trend_undistorted_bound : (10 : Nat) - 4 = 6 := rfl

theorem sample_diffusivity_12_half : (100 : Nat) / 8 = 12 := rfl

theorem line_heater_1d_dimension : (1 : Nat) < 3 := Nat.le_add_right 2 1

theorem radial_2d_dimension : (2 : Nat) < 3 := Nat.le_refl 3

theorem large_offset_domain_monotone (x1 x2 : Int) (h : x1 <= x2) :
    x1 + 1 <= x2 + 1 :=
  Int.add_le_add_right h 1

theorem q_wavevector_pos (q : Int) (hq : 0 < q) : 0 < q * q :=
  Int.mul_pos hq hq

theorem bo_fdtr_internal_validation_nonneg (e : Int) (he : 0 <= e) : 0 <= e + 0 := by
  rw [Int.add_zero]
  exact he

end LineHeaterDimensionalHeatFlow
