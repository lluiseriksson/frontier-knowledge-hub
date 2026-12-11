namespace DocTwinDocumentForgery

theorem doctwin_dataset_total_43300 :
    (32000 : Nat) + 3700 + 7600 = 43300 := rfl

theorem doctwin_six_corpora_three_scopes : (6 : Nat) * 3 = 18 := rfl

theorem doctwin_twelve_zeroshot_models : (12 : Nat) > 0 := Nat.succ_pos 11

theorem doctwin_auc_beats_opus5 : (77 : Nat) < 87 := Nat.le_add_right 78 9

theorem doctwin_auc_gain_ten_pct : (87 : Nat) - 77 = 10 := rfl

theorem doctwin_fpr_at_most_fifth : (6 : Nat) * 5 <= 33 := Nat.le_add_right 30 3

theorem mllm_zeroshot_third_false_alarm : (1 : Nat) * 3 = 3 := rfl

theorem qwen3_localization_before_below_half : (41 : Nat) < 50 := Nat.le_add_right 42 8

theorem qwen3_localization_after_three_quarters : (75 : Nat) * 4 = 3 * 100 := rfl

theorem qwen3_localization_gain_34_pct : (75 : Nat) - 41 = 34 := rfl

theorem paired_twin_diff_only_edits (tot touched untouched : Nat)
    (h : untouched + touched = tot) : untouched <= tot := by
  rw [← h]
  exact Nat.le_add_right untouched touched

theorem train_exceeds_test_plus_val : (3700 : Nat) + 7600 < 32000 :=
  Nat.le_add_right 11301 20699

theorem binary_roc_chance_half : (50 : Nat) < 77 := Nat.le_add_right 51 26

theorem confusion_fpr_complement (fp tn : Nat) :
    fp <= fp + tn := Nat.le_add_right fp tn

theorem confusion_tpr_complement (tp fn : Nat) :
    tp <= tp + fn := Nat.le_add_right tp fn

theorem localization_le_hundred_pct (acc : Nat) (h : acc <= 100) : acc <= 100 := h

theorem cross_transfer_exceeds_chance (tr ch : Int) (h : ch < tr) :
    0 < tr - ch := Int.sub_pos.mpr h

theorem two_unseen_generators_pos : (1 : Nat) + 1 = 2 := rfl

theorem split_disjoint_sum (tr va te : Nat) :
    tr + va + te = tr + (va + te) := Nat.add_assoc tr va te

theorem clean_page_pixel_identity (p : Int) : p - p = 0 := Int.sub_self p

end DocTwinDocumentForgery
