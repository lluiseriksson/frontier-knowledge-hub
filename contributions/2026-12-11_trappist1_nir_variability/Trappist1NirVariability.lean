namespace Trappist1NirVariability

theorem pseudocont_interpolation_convex_identity (t fb fr : Int) :
    fb + t * (fr - fb) = (1 - t) * fb + t * fr := by
  rw [Int.mul_sub, Int.sub_mul, Int.one_mul]
  repeat rw [Int.sub_eq_add_neg]
  ac_rfl

theorem pseudocont_bounds_ordered (fb fr n d : Int)
    (hfb : fb <= fr) (hn : 0 <= n) (hnd : n <= d) :
    fb * d <= fb * d + n * (fr - fb) ∧ fb * d + n * (fr - fb) <= fr * d := by
  have hfr : 0 <= fr - fb := Int.sub_nonneg.mpr hfb
  have h1 : 0 <= n * (fr - fb) := Int.mul_nonneg hn hfr
  refine And.intro (Int.le_add_of_nonneg_right h1) ?_
  have h2 : n * (fr - fb) <= d * (fr - fb) := Int.mul_le_mul_of_nonneg_right hnd hfr
  have hadd := Int.add_le_add_left h2 (fb * d)
  have hrhs : fb * d + d * (fr - fb) = fr * d := by
    rw [Int.mul_sub, Int.mul_comm d fr, Int.mul_comm d fb]
    rw [Int.sub_eq_add_neg]
    have z : fb * d + -(fb * d) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : fb * d + (fr * d + -(fb * d)) = fr * d + (fb * d + -(fb * d)) := by ac_rfl
    rw [har, z, Int.add_zero]
  rw [hrhs] at hadd
  exact hadd

theorem spot_contrast_exact_factor (fphot fspot fi df : Int) :
    ((1 - fi) * fphot + fi * fspot) - ((1 - fi - df) * fphot + (fi + df) * fspot) =
      df * (fphot - fspot) := by
  rw [Int.sub_mul, Int.sub_mul, Int.add_mul, Int.mul_sub]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.add_mul, Int.neg_mul]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]
  rw [Int.one_mul]
  have z1 : fphot + -fphot = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : -(fi * fphot) + fi * fphot = 0 := by
    rw [Int.add_comm (-(fi * fphot)), ← Int.sub_eq_add_neg, Int.sub_self]
  have z3 : fi * fspot + -(fi * fspot) = 0 := by
    rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : ((fphot + -(fi * fphot)) + fi * fspot) +
      (((-fphot + fi * fphot) + df * fphot) + (-(fi * fspot) + -(df * fspot))) =
      (df * fphot + -(df * fspot)) +
        ((fphot + -fphot) + (-(fi * fphot) + fi * fphot) + (fi * fspot + -(fi * fspot))) := by ac_rfl
  rw [har, z1, z2, z3, Int.add_zero, Int.add_zero, Int.add_zero]

theorem spot_cooler_than_photosphere (fphot fspot df : Int)
    (hs : fspot < fphot) (hd : 0 < df) :
    0 < df * (fphot - fspot) :=
  Int.mul_pos hd (Int.sub_pos.mpr hs)

theorem broadband_var_exceeds_one_pct : (106 : Nat) > 100 := Nat.le_add_right 101 5

theorem nine_hst_epochs_pos : (9 : Nat) > 0 := Nat.succ_pos 8

theorem time_span_42_tenths_yr : (42 : Nat) > 40 := Nat.le_add_right 41 1

theorem epoch_scatter_range_ordered : (170 : Nat) < 320 := Nat.le_add_right 171 149

theorem delta_t_below_28_kelvin (dt : Nat) (h : dt < 28) : dt <= 27 :=
  Nat.le_of_lt_succ h

theorem water_band_suppression_lt (v_h2o v_enh : Int) (h : v_h2o < v_enh) :
    0 < v_enh - v_h2o := Int.sub_pos.mpr h

theorem pabeta_flux_integral_nonneg (f dlam : Int) (hf : 0 <= f) (hd : 0 <= dlam) :
    0 <= f * dlam := Int.mul_nonneg hf hd

theorem wavelength_window_ordered (l1 l2 l3 : Int) (h1 : l1 < l2) (h2 : l2 < l3) :
    l1 < l3 := Int.lt_trans h1 h2

theorem spot_filling_factor_complement (f : Int) : f + (1 - f) = 1 := by
  rw [Int.sub_eq_add_neg]
  have z : f + -f = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : f + (1 + -f) = 1 + (f + -f) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem scatter_lt_broadband_ppm : (320 : Nat) < 10600 := Nat.le_add_right 321 10279

theorem epoch_flux_ratio_diff_zero (f : Int) : f - f = 0 := Int.sub_self f

theorem stellar_activity_monotonicity (a1 a2 : Int) (h : a1 <= a2) :
    0 <= a2 - a1 := Int.sub_nonneg.mpr h

theorem nir_wavelength_band_span_pos (w1 w2 : Int) (h : w1 < w2) :
    0 < w2 - w1 := Int.sub_pos.mpr h

theorem model_comparison_count_two : (1 : Nat) + 1 = 2 := rfl

theorem chromospheric_excess_pos (e_tot e_phot : Int) (h : e_phot < e_tot) :
    0 < e_tot - e_phot := Int.sub_pos.mpr h

theorem cycle_baseline_positive (yr : Nat) (hy : 0 < yr) : 0 < yr := hy

end Trappist1NirVariability
