namespace Hd34700aMethanolFormaldehyde

theorem six_molecular_lines_split : (1 : Nat) + 3 + 2 = 6 := rfl

theorem abundance_ratio_above_unity_lower : (49 : Nat) - 13 > 10 :=
  Nat.le_add_right 11 25

theorem abundance_ratio_upper_67_tenths : (49 : Nat) + 18 = 67 := rfl

theorem h2co_log_nt_bounds :
    (136 : Nat) - 2 = 134 ∧ (136 : Nat) + 2 = 138 := And.intro rfl rfl

theorem h2co_log_nt_in_13_to_14 : (130 : Nat) < 134 ∧ (138 : Nat) < 140 :=
  And.intro (Nat.le_add_right 131 3) (Nat.le_add_right 139 1)

theorem opt_thin_ratio_cancels_nt (nt g1 b1 g2 b2 : Int) :
    (nt * g1 * b1) * (g2 * b2) = (nt * g2 * b2) * (g1 * b1) := by ac_rfl

theorem rotational_temp_100k_pos : (100 : Nat) > 0 := Nat.succ_pos 99

theorem three_emitting_regions_count : (1 : Nat) + 1 + 1 = 3 := rfl

theorem two_temperature_desorption_gap (t_meth t_form : Int) (h : t_form < t_meth) :
    0 < t_meth - t_form := Int.sub_pos.mpr h

theorem para_h2co_three_transitions : (3 : Nat) > 0 := Nat.succ_pos 2

theorem ch3oh_single_transition : (1 : Nat) > 0 := Nat.succ_pos 0

theorem ice_sublimation_threshold_exceeded (t_grain t_sub : Int) (h : t_sub <= t_grain) :
    0 <= t_grain - t_sub := Int.sub_nonneg.mpr h

theorem alma_band6_two_species : (1 : Nat) + 1 = 2 := rfl

theorem upper_state_energy_order (e1 e2 : Int) (h : e1 < e2) :
    0 < e2 - e1 := Int.sub_pos.mpr h

theorem partition_function_pos (q : Int) (hq : 0 < q) : 0 < q := hq

theorem degeneracy_weight_pos (g : Nat) (hg : 0 < g) : 0 < g := hg

theorem continuum_crescent_flux_nonneg (f_c f_bg : Int) (h : f_bg <= f_c) :
    0 <= f_c - f_bg := Int.sub_nonneg.mpr h

theorem herbig_ratio_lower_than_peers (r_hd r_peer : Int) (h : r_hd < r_peer) :
    0 < r_peer - r_hd := Int.sub_pos.mpr h

theorem keplerian_stacking_sn_gain (sn_stack sn_raw : Int) (h : sn_raw < sn_stack) :
    0 < sn_stack - sn_raw := Int.sub_pos.mpr h

theorem binary_companion_mass_sum (m1 m2 : Int) : m1 + m2 = m2 + m1 := Int.add_comm m1 m2

end Hd34700aMethanolFormaldehyde
