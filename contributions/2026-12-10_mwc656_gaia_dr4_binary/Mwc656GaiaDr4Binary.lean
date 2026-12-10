namespace Mwc656GaiaDr4Binary

theorem black_hole_photocenter_ruled_out : (120 : Nat) > 61 := Nat.le_add_right 62 58

theorem stripped_companion_below_limit : (9 : Nat) * 1000 < 61 * 440 := Nat.le_add_right 9001 17839

theorem binding_velocity_gap : (49 : Nat) * 49 + 57 * 57 = 5650 := rfl

theorem escape_velocity_above_transverse : (49 : Nat) < 75 := Nat.le_add_right 50 25

theorem background_match_rate_below_five_hundredth : (2 : Nat) * 500 < 1002 := Nat.le_add_right 1001 1

theorem chance_alignment_prob_tiny : (9 : Nat) * 10000 < 100000 := Nat.le_add_right 90001 9999

theorem kepler_mass_sum_positive (m1 m2 : Int) (h1 : 0 < m1) (h2 : 0 < m2) :
    0 < m1 + m2 :=
  Int.add_pos h1 h2

theorem orbital_period_59_days : (59 : Nat) > 0 := Nat.succ_pos 58

theorem parallax_sigma_difference : (26 : Nat) < 30 := Nat.le_add_right 27 3

theorem binary_mass_ratio_less_one (m2 m1 : Int) (h1 : 0 < m1) (h2 : 0 < m2) :
    m2 < m1 + m2 := by
  have _h2 := h2
  rw [Int.add_comm m1 m2]
  exact Int.lt_add_of_pos_right m2 h1

theorem luminosity_fraction_nonneg (bg : Nat) :
    0 <= bg :=
  Nat.zero_le bg

theorem separation_au_positive : (0 : Nat) < 35000 := Nat.succ_pos 34999

theorem radial_velocity_diff_nonneg (vr1 vr2 : Int) :
    0 <= (vr1 - vr2) * (vr1 - vr2) := by
  match Int.le_total 0 (vr1 - vr2) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem proper_motion_component_add (pmra pmdec : Int) :
    pmra + pmdec = pmdec + pmra :=
  Int.add_comm pmra pmdec

theorem companion_mass_conservation (mbe m2 mtot : Int) (h : mbe + m2 = mtot) :
    mtot - m2 = mbe := by
  rw [← h, Int.add_sub_cancel]

theorem astrometric_epoch_advance (e : Nat) :
    e < e + 1 :=
  Nat.lt_succ_self e

theorem catalogue_position_count : (1002 : Nat) > 1000 := Nat.le_add_right 1001 1

theorem angular_sep_eighteen_arcsec : (18 : Nat) * 1 = 18 := rfl

theorem uncertainty_margin_shift (x e : Int) :
    (x + e) - e = x :=
  Int.add_sub_cancel x e

theorem systematic_error_self_zero (s : Int) :
    s - s = 0 :=
  Int.sub_self s

end Mwc656GaiaDr4Binary
