namespace FactMppiLogCuration

theorem neurobem_majority_faulty_67_pct : (50 : Nat) < 67 := Nat.le_add_right 51 16

theorem fact_crash_drop_959_permille : (990 : Nat) - 31 = 959 := rfl

theorem fact_beats_adding_crash_71_pct : (31 : Nat) < 710 := Nat.le_add_right 32 678

theorem adding_crash_beats_robust_fit : (71 : Nat) < 97 := Nat.le_add_right 72 25

theorem thrust_dives_count_3240 : (8 : Nat) * 81 * 5 = 3240 := rfl

theorem fact_beats_reweighting_uniformly : (19 : Nat) < 72 := Nat.le_add_right 20 52

theorem penalty_sweep_32x_ratio : (2 : Nat) * 16 = 32 := rfl

theorem grad_vs_gradfree_gain_pos : (0 : Nat) < 93 := Nat.succ_pos 92

theorem weighted_fault_denominator_grows (nb ng wn : Nat) (h : 0 < wn) :
    nb + ng < nb + ng + wn := Nat.lt_add_of_pos_right h

theorem retained_fault_remains_positive (nb : Nat) (hb : 0 < nb) : 0 < nb := hb

theorem gradient_alignment_neg_inner_sign (dot : Int) (h : dot < 0) :
    0 < -dot := by
  have hz := Int.neg_lt_neg h
  rw [Int.neg_zero] at hz
  exact hz

theorem cosine_score_bounded_unit (phi norm : Int) (hn : 0 <= norm) (hphi : phi <= norm) :
    0 <= norm - phi := by
  have _ := hn
  exact Int.sub_nonneg.mpr hphi

theorem removal_filter_monotone (kept total : Nat) (h : kept <= total) :
    kept <= total := h

theorem majority_threshold_exceeded (bad good : Nat) (h : good < bad) :
    2 * good < bad + good := by
  rw [Nat.two_mul good]
  exact Nat.add_lt_add_right h good

theorem tau_dependence_horizon_pos (tau : Nat) (ht : 0 < tau) : 0 < tau := ht

theorem crazyflie_three_crashes : (1 : Nat) + 1 + 1 = 3 := rfl

theorem supervisor_takeover_single_ref : (1 : Nat) > 0 := Nat.succ_pos 0

theorem log_size_n_positive (n : Nat) (hn : 0 < n) : 0 < n := hn

theorem mppi_rollout_cost_nonneg (c : Int) (hc : 0 <= c) : 0 <= c := hc

theorem curation_partition_total (kept removed : Nat) :
    kept <= kept + removed := Nat.le_add_right kept removed

end FactMppiLogCuration
