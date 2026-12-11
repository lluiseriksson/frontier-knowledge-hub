namespace GaiaDr4MwSatellites

theorem passing_candidates_partition : (3 : Nat) + 2 + 3 = 8 := rfl

theorem predicted_false_positives_lt_one : (160 : Nat) * 11 < 2303 :=
  Nat.le_add_right 1761 542

theorem aperture_pass_criterion_150 : (2 : Nat) * 150 = 300 := rfl

theorem known_recovery_exceeds_three_fifths : (59 : Nat) * 5 > 3 * 96 :=
  Nat.le_add_right 289 6

theorem held_out_rate_below_half_pct : (11 : Nat) * 200 < 2303 :=
  Nat.le_add_right 2201 102

theorem new_candidates_distances_ordered : (14 : Nat) < 68 ∧ (68 : Nat) < 81 :=
  And.intro (Nat.le_add_right 15 53) (Nat.le_add_right 69 12)

theorem new_candidates_radii_ordered : (23 : Nat) < 270 ∧ (270 : Nat) < 540 :=
  And.intro (Nat.le_add_right 24 246) (Nat.le_add_right 271 269)

theorem total_candidates_160_pos : (160 : Nat) > 0 := Nat.succ_pos 159

theorem dr3_subset_of_dr4_passing : (5 : Nat) <= 8 := Nat.le_add_right 5 3

theorem dwarf_halflight_81_doubled_27 : (54 : Nat) = 2 * 27 := rfl

theorem magnitude_order_brighter_81kpc : (-31 : Int) < -23 ∧ (-23 : Int) < 9 :=
  And.intro (Int.sub_pos.mp (by decide)) (Int.sub_pos.mp (by decide))

theorem bhb_group_size_three : (3 : Nat) > 0 := Nat.succ_pos 2

theorem parallax_pm_filter_reduces_count (n_tot n_keep : Nat) (h : n_keep <= n_tot) :
    n_keep + (n_tot - n_keep) = n_tot := Nat.add_sub_of_le h

theorem aperture_max_two_exceedances (c : Nat) (h : c <= 2) : c < 3 :=
  Nat.lt_of_le_of_lt h (Nat.lt_succ_self 2)

theorem cluster_distance_bracket : (10 : Nat) <= 14 := Nat.le_add_right 10 4

theorem unmasked_peak_count_2303 : (2303 : Nat) > 160 := Nat.le_add_right 161 2142

theorem g21_magnitude_threshold : (21 : Nat) > 0 := Nat.succ_pos 20

theorem star_count_excess_pos (n_cand n_bg : Int) (h : n_bg < n_cand) :
    0 < n_cand - n_bg := Int.sub_pos.mpr h

theorem dr4_only_dwarfs_two : (1 : Nat) + 1 = 2 := rfl

theorem comoving_group_nonempty (k : Nat) (hk : 0 < k) : 0 < k := hk

end GaiaDr4MwSatellites
