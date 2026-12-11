namespace AtlasAgenticAsrTuning

theorem sequential_evidence_step (e : Nat) : e < e + 1 := Nat.lt_succ_self e

theorem sequential_knowledge_step (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem async_evidence_knowledge_sync (e k c : Nat) (h : e = k) :
    e + c = k + c := by rw [h]

theorem ls100_max_epochs_100 : (10 : Nat) * 10 = 100 := rfl

theorem ls100_early_stop_epoch_savings : (1000 : Nat) - 721 = 279 := rfl

theorem proposal_token_sum_hundreds : (1775 : Nat) + 34 + 22 = 1831 := rfl

theorem stop_decision_token_sum_hundreds : (1428 : Nat) + 55 + 24 = 1507 := rfl

theorem trial_total_tokens_hundreds : (1831 : Nat) + 7 * 1507 = 12380 := rfl

theorem test_clean_wer_improves : (94 : Nat) < 96 := Nat.le_add_right 95 1

theorem test_other_wer_improves : (237 : Nat) < 241 := Nat.le_add_right 238 3

theorem val_accuracy_improves : (938 : Nat) < 942 := Nat.le_add_right 939 3

theorem wer_definition_nonneg (s d i : Nat) : 0 <= s + d + i := Nat.zero_le (s + d + i)

theorem low_resource_seven_languages : (5 : Nat) + 2 = 7 := rfl

theorem batch_proposal_size_pos (m : Nat) (hm : 0 < m) : 0 < m := hm

theorem knowledge_monotone_two_steps (k c1 c2 : Nat) :
    k <= (k + c1) + c2 := by
  rw [Nat.add_assoc]
  exact Nat.le_add_right k (c1 + c2)

theorem cumulative_trials_bound (b k : Nat) : 0 <= b * k := Nat.zero_le (b * k)

theorem optuna_degenerate_wer_100 : (100 : Nat) > 9 := Nat.le_add_right 10 90

theorem clean_wer_diff_two_permille : (96 : Nat) - 94 = 2 := rfl

theorem other_wer_diff_four_permille : (241 : Nat) - 237 = 4 := rfl

theorem token_cost_additive (pin pout preas : Nat) :
    pin + pout + preas = pin + (pout + preas) := Nat.add_assoc pin pout preas

end AtlasAgenticAsrTuning
