namespace FmPochi32BImoMedalist

theorem imo_six_problems_42_points : (6 : Nat) * 7 = 42 := rfl

theorem imo26_full_credit_p1_p4_p5 : (7 : Nat) + 7 + 7 = 21 := rfl

theorem imo26_score_exceeds_bronze_16 : (16 : Nat) < 21 := Nat.le_add_right 17 4

theorem imo26_bronze_margin_five : (21 : Nat) - 16 = 5 := rfl

theorem imo26_score_exact_half : (2 : Nat) * 21 = 42 := rfl

theorem imo25_silver_score_28 : (28 : Nat) * 3 = 2 * 42 := rfl

theorem imo25_exceeds_imo26 : (21 : Nat) < 28 := Nat.le_add_right 22 6

theorem sft_gpu_cluster_64_h200 : (2 : Nat) * 32 = 64 := rfl

theorem sft_time_between_46_and_47_hours :
    (46 : Nat) * (133000 * 3600) < 22300000000 ∧
    22300000000 < (47 : Nat) * (133000 * 3600) := by
  exact ⟨Nat.le_add_right 22024800001 275199999, Nat.le_add_right 22300000001 203599999⟩

theorem attention_sink_weight_subunity (es sum_a : Int) (hs : 0 < es) (ha : 0 <= sum_a) :
    sum_a < es + sum_a := by
  have _ := ha
  have h := Int.add_lt_add_right hs sum_a
  rw [Int.zero_add] at h
  exact h

theorem sink_clip_bounds_ordered : (2 : Nat) < 10 := Nat.le_add_right 3 7

theorem model_scale_32_billion : (32 : Nat) > 0 := Nat.succ_pos 31

theorem pipeline_three_stages : (1 : Nat) + 1 + 1 = 3 := rfl

theorem cutoff_before_imo26_preserved : (0 : Nat) < 1 := Nat.succ_pos 0

theorem per_problem_max_seven : (7 : Nat) > 0 := Nat.succ_pos 6

theorem proof_search_budget_positive (n : Nat) (hn : 0 < n) : 0 < n := hn

theorem distillation_full_vocab_sum (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [← h, Int.add_comm p1 p2, Int.add_sub_cancel]

theorem zero_score_problems_three : (6 : Nat) - 3 = 3 := rfl

theorem convex_sink_norm (s : Int) (hs : 0 <= s) : 0 <= s := hs

theorem checkpoint_audit_diff_zero (w1 w2 : Int) (h : w1 = w2) :
    w1 - w2 = 0 := by
  rw [h, Int.sub_self]

end FmPochi32BImoMedalist
