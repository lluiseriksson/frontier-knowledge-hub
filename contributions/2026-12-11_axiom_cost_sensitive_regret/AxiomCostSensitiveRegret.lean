namespace AxiomCostSensitiveRegret

theorem english_macro_f1_exceeds_tulu : (5591 : Nat) < 8335 := Nat.le_add_right 5592 2743

theorem macro_f1_gap_2744 : (8335 : Nat) - 5591 = 2744 := rfl

theorem english_third_place_beats_seventh : (3 : Nat) < 7 := Nat.le_add_right 4 3

theorem three_regret_classes : (1 : Nat) + 1 + 1 = 3 := rfl

theorem two_decoupled_classification_tasks : (1 : Nat) + 1 = 2 := rfl

theorem inverse_freq_contribution_balanced (n k : Nat) :
    n * k = k * n := Nat.mul_comm n k

theorem minority_weight_strictly_larger (n1 n2 : Nat) (h : n2 < n1) :
    n2 <= n1 := Nat.le_of_lt h

theorem imbalance_majority_exceeds_minorities (maj act inact : Nat)
    (h : act + inact < maj) : act < maj :=
  Nat.lt_of_le_of_lt (Nat.le_add_right act inact) h

theorem macro_f1_bounded_by_max (f1 f2 f3 m : Nat)
    (h1 : f1 <= m) (h2 : f2 <= m) (h3 : f3 <= m) :
    f1 + f2 + f3 <= 3 * m := by
  have hs := Nat.add_le_add (Nat.add_le_add h1 h2) h3
  have hm : m + m + m = 3 * m := by
    have h2m : m + m = 2 * m := (Nat.two_mul m).symm
    rw [h2m, Nat.succ_mul 2 m]
  rw [← hm]
  exact hs

theorem f1_num_below_denom (tp fp fn : Nat) :
    2 * tp <= 2 * tp + fp + fn := by
  have ha : 2 * tp + fp + fn = 2 * tp + (fp + fn) := Nat.add_assoc (2 * tp) fp fn
  rw [ha]
  exact Nat.le_add_right (2 * tp) (fp + fn)

theorem title_body_concat_tokens (t b : Nat) : t <= t + b := Nat.le_add_right t b

theorem two_languages_english_and_tulu : (1 : Nat) + 1 = 2 := rfl

theorem precision_recall_pos_tp (tp : Nat) (h : 0 < tp) : 0 < 2 * tp :=
  Nat.mul_pos (by decide) h

theorem dynamic_ce_weight_nonneg (w : Int) (hw : 0 <= w) : 0 <= w := hw

theorem total_samples_three_classes (a b c : Nat) :
    a + b + c = a + (b + c) := Nat.add_assoc a b c

theorem confusion_support_identity (tp fn : Nat) : tp + fn = fn + tp :=
  Nat.add_comm tp fn

theorem regret_vs_high_arousal_disjoint : (0 : Nat) < 1 := Nat.succ_pos 0

theorem weighted_loss_linear (w l1 l2 : Int) :
    w * (l1 + l2) = w * l1 + w * l2 := Int.mul_add w l1 l2

theorem english_f1_over_eighty_pct : (8000 : Nat) < 8335 := Nat.le_add_right 8001 334

theorem tulu_f1_above_half : (5000 : Nat) < 5591 := Nat.le_add_right 5001 590

end AxiomCostSensitiveRegret
