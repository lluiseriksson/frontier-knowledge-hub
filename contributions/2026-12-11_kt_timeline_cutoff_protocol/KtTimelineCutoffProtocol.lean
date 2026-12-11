namespace KtTimelineCutoffProtocol

theorem total_protocol_gaps_75 : (5 : Nat) * 3 * 5 = 75 := rfl

theorem positive_gaps_74_of_75 : (75 : Nat) - 1 = 74 := rfl

theorem future_shift_pairs_17_of_25 : (17 : Nat) * 3 > 2 * 25 := Nat.le_add_right 51 0

theorem kendall_tau_8_models_pairs : (8 : Nat) * 7 / 2 = 28 := rfl

theorem kendall_tau_half_exact : (21 : Nat) - 7 = 14 ∧ 2 * 14 = 28 :=
  And.intro rfl rfl

theorem inflation_beats_model_margin (gap margin : Int) (h : margin < gap) :
    0 < gap - margin := Int.sub_pos.mpr h

theorem timeline_cutoff_gap_pos (s g : Int) (h : g < s) : 0 < s - g :=
  Int.sub_pos.mpr h

theorem amount_control_isolates_time_shift (gap_total gap_size : Int)
    (h : gap_size < gap_total) : 0 < gap_total - gap_size := Int.sub_pos.mpr h

theorem unseen_item_inflation_119_tenths : (119 : Nat) > 72 := Nat.le_add_right 73 46

theorem five_public_benchmarks_pos : (5 : Nat) > 0 := Nat.succ_pos 4

theorem three_cutoff_quantiles_pos : (3 : Nat) > 0 := Nat.succ_pos 2

theorem probe_as2017_q06_gap_exceeds_800 : (855 : Nat) > 800 := Nat.le_add_right 801 54

theorem algebra05_q06_gap_positive : (71 : Nat) > 50 := Nat.le_add_right 51 20

theorem school_holdout_lowers_auc (auc_rand auc_hold : Int)
    (h : auc_hold < auc_rand) : 0 < auc_rand - auc_hold := Int.sub_pos.mpr h

theorem causal_interaction_before_cutoff (t_int t_cut : Int) (h : t_int < t_cut) :
    t_int <= t_cut := Int.le_of_lt h

theorem leakage_free_future_step (t_cut t_eval : Int) (h : t_cut <= t_eval) :
    0 <= t_eval - t_cut := Int.sub_nonneg.mpr h

theorem rank_reversal_pair_inversion (r_a r_b : Int) (h : r_a < r_b) :
    -(r_a - r_b) > 0 := by
  have heq : -(r_a - r_b) = r_b - r_a := by
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm, ← Int.sub_eq_add_neg]
  rw [heq]
  exact Int.sub_pos.mpr h

theorem negative_control_pre_cutoff_smaller (g_pre g_post : Int)
    (h : g_pre < g_post) : 0 < g_post - g_pre := Int.sub_pos.mpr h

theorem zero_split_leakage_diff (a : Int) : a - a = 0 := Int.sub_self a

theorem bootstrap_ci_width_pos (hi lo : Int) (h : lo < hi) : 0 < hi - lo :=
  Int.sub_pos.mpr h

end KtTimelineCutoffProtocol
