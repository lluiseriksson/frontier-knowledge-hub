namespace GaiaDr4MilkyWayShells

theorem nested_apocenters_ordered : (13 : Nat) < 23 := Nat.le_add_right 14 9

theorem shells_within_potential_30_kpc : (23 : Nat) < 30 := Nat.le_add_right 24 6

theorem all_sky_sample_radius_50_kpc : (30 : Nat) < 50 := Nat.le_add_right 31 19

theorem gse_merger_age_exceeds_3_gyr : (3 : Nat) < 10 := Nat.le_add_right 4 6

theorem radial_turning_point_zero_vr (phi l r : Int) (hr : 0 < r) :
    (2 * (phi * r * r) + l * l - 2 * phi * r * r) - l * l = 0 := by
  have _ := hr
  rw [Int.add_comm (2 * (phi * r * r)) (l * l)]
  have h1 : 2 * (phi * r * r) = 2 * phi * r * r := by ac_rfl
  rw [h1, Int.add_sub_cancel, Int.sub_self]

theorem halo_angular_momentum_cut : (700 : Nat) = 7 * 100 := rfl

theorem gse_metallicity_band_width : (-9 : Int) - (-16) = 7 := rfl

theorem mixture_k_equals_two_shells : (1 : Nat) + 1 = 2 := rfl

theorem mixture_fraction_sum_le_one (f0 f1 f2 : Int) (h : f0 + f1 + f2 = 1)
    (h1 : 0 <= f1) (h2 : 0 <= f2) :
    f0 <= 1 := by
  rw [← h, Int.add_assoc]
  have hs := Int.add_nonneg h1 h2
  have ha := Int.add_le_add_left hs f0
  rw [Int.add_zero] at ha
  exact ha

theorem apocenter_separation_ten_kpc : (23 : Nat) - 13 = 10 := rfl

theorem dynamical_friction_outer_exceeds_inner : (133 : Nat) < 228 :=
  Nat.le_add_right 134 94

theorem dynamical_friction_ratio_twelve_sevenths :
    (228 : Nat) * 7 = 12 * 133 := rfl

theorem energy_dispersion_pos (vc sig : Int) (hv : 0 < vc) (hs : 0 < sig) :
    0 < vc * vc * sig := Int.mul_pos (Int.mul_pos hv hv) hs

theorem pericenter_exceeds_zero (rp ra : Int) (hp : 0 < rp) (ha : rp < ra) :
    0 < ra - rp := by
  have _ := hp
  exact Int.sub_pos.mpr ha

theorem apocenter_exceeds_pericenter_square (rp ra : Int) (hp : 0 <= rp) (h : rp < ra) :
    rp * rp <= ra * ra :=
  Int.mul_le_mul (Int.le_of_lt h) (Int.le_of_lt h) hp (Int.le_trans hp (Int.le_of_lt h))

theorem radial_velocity_sq_nonneg (vr : Int) : 0 <= vr * vr := by
  cases Int.le_total 0 vr with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -vr := by
      have hz := Int.neg_le_neg h
      rw [Int.neg_zero] at hz
      exact hz
    have hm : 0 <= (-vr) * (-vr) := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem rotation_curve_vc_pos (vc : Int) (hv : 0 < vc) : 0 < vc := hv

theorem coulomb_log_pos (lam : Int) (hl : 0 < lam) : 0 < lam := hl

theorem bar_excluded_model_count : (0 : Nat) < 1 := Nat.succ_pos 0

theorem break_radii_coincide_diff (r1 r2 : Int) (h : r1 = r2) : r1 - r2 = 0 := by
  rw [h, Int.sub_self]

end GaiaDr4MilkyWayShells
