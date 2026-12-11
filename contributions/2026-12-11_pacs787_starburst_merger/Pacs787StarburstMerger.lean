namespace Pacs787StarburstMerger

theorem hubble_inclination_trig_unity (q q0 : Int) :
    (q * q - q0 * q0) + (1 - q * q) = 1 - q0 * q0 := by
  repeat rw [Int.sub_eq_add_neg]
  have zq : q * q + -(q * q) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      ((q * q + -(q0 * q0)) + (1 + -(q * q))) =
      (1 + -(q0 * q0)) + (q * q + -(q * q)) := by ac_rfl
  rw [har, zq, Int.add_zero]

theorem edge_on_cos_zero (q0 : Int) : q0 * q0 - q0 * q0 = 0 := Int.sub_self _

theorem hubble_axis_ratio_nonneg (q q0 : Int) (h : q0 * q0 <= q * q) :
    0 <= q * q - q0 * q0 := Int.sub_nonneg.mpr h

theorem toomre_cleared_identity (fg v q s : Int) (h : fg * v * q * (fg * v * q) = 2 * (s * s)) :
    fg * v * q * (fg * v * q) - 2 * (s * s) = 0 := by rw [h, Int.sub_self]

theorem toomre_instability_vs_unity (qsq denom : Int) (h : qsq < denom) :
    0 < denom - qsq := Int.sub_pos.mpr h

theorem cos_transition_j5_to_j4_diff : (5 : Nat) - 4 = 1 := by decide

theorem co_flux_ratio_numerator_pos (r m : Nat) (hr : 0 < r) (hm : 0 < m) :
    0 < m * r := Nat.mul_pos hm hr

theorem dust_cmb_excess_pos (bdust bcmb : Int) (h : bcmb < bdust) :
    0 < bdust - bcmb := Int.sub_pos.mpr h

theorem one_minus_exp_tau_nonneg (e : Int) (h : e <= 1) : 0 <= 1 - e :=
  Int.sub_nonneg.mpr h

theorem redshift_exact_1525 : (1000 : Nat) + 1525 = 2525 := by decide

theorem resolution_35_mas_gcd : (1000 : Nat) * 7 = 35 * 200 := by decide

theorem radio_freq_ratio_gt_two : (7 : Nat) * 2 < 3 * 5 := by decide

theorem merger_two_galaxies_pair : (1 : Nat) + 1 = 2 := rfl

theorem first_passage_gas_plus_stars (mg ms : Nat) :
    mg + ms = ms + mg := Nat.add_comm mg ms

theorem radio_jet_distance_20kpc_pos : (0 : Nat) < 20 := by decide

theorem surface_density_denominator_pos (sig : Int) (h : 0 < sig) : 0 < sig := h

theorem inclination_sin_sq_nonneg (q : Int) (h : q * q <= 1) :
    0 <= 1 - q * q := Int.sub_nonneg.mpr h

theorem circular_velocity_sq_pos (v : Int) (hv : 0 < v) : 0 < v * v :=
  Int.mul_pos hv hv

theorem velocity_dispersion_sq_pos (s : Int) (hs : 0 < s) : 0 < 2 * (s * s) :=
  Int.mul_pos (by decide : (0 : Int) < 2) (Int.mul_pos hs hs)

theorem bulge_disk_conservation (b d : Nat) : b <= b + d := Nat.le_add_right b d

end Pacs787StarburstMerger
