namespace BrainTumorTransferAnalysis

theorem confusion_accuracy_le_one (correct total : Nat) (h : correct <= total) :
    0 <= total - correct := by
  have _h := h
  exact Nat.zero_le (total - correct)

theorem f1_num_le_denom (tp fp fn : Nat) :
    2 * tp <= 2 * tp + fp + fn := by
  rw [Nat.add_assoc]
  exact Nat.le_add_right (2 * tp) (fp + fn)

theorem harmonic_sandwich_lower (num d1 d2 : Nat)
    (h1 : d1 <= d2) :
    num * d1 <= num * d2 :=
  Nat.mul_le_mul_left num h1

theorem trainable_head_strict_subset (pback phead : Nat) (hb : 0 < pback) :
    phead < pback + phead := by
  rw [Nat.add_comm pback phead]
  exact Nat.lt_add_of_pos_right hb

theorem four_tumor_classes_partition (c1 c2 c3 c4 tot : Nat)
    (h : c1 + c2 + c3 + c4 = tot) :
    c1 <= tot := by
  rw [← h, Nat.add_assoc, Nat.add_assoc]
  exact Nat.le_add_right c1 (c2 + (c3 + c4))

theorem resnet_larger_than_efficientnet : (23500000 : Nat) > 4000000 := Nat.le_add_right 4000001 19499999

theorem sensitivity_plus_fn_total (tp fn : Nat) :
    (tp + fn) - fn = tp :=
  Nat.add_sub_cancel tp fn

theorem specificity_plus_fp_total (tn fp : Nat) :
    (tn + fp) - fp = tn :=
  Nat.add_sub_cancel tn fp

theorem balanced_acc_double (s1 s2 : Int) :
    s1 + s2 = s2 + s1 :=
  Int.add_comm s1 s2

theorem transfer_epoch_advance (e : Nat) :
    e < e + 1 :=
  Nat.lt_succ_self e

theorem mri_slice_count_pos (s : Nat) :
    0 < s + 1 :=
  Nat.succ_pos s

theorem feature_map_dim_prod_pos (h w : Nat) (hh : 0 < h) (hw : 0 < w) :
    0 < h * w :=
  Nat.mul_pos hh hw

theorem model_selection_monotone (a1 a2 : Int) (h : a1 < a2) :
    0 < a2 - a1 :=
  Int.sub_pos_of_lt h

theorem loss_residual_nonneg (d : Int) :
    0 <= d * d := by
  match Int.le_total 0 d with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem recall_precision_gap_self (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem validation_split_assoc (tr va te : Nat) :
    (tr + va) + te = tr + (va + te) :=
  Nat.add_assoc tr va te

theorem augmentation_scale_one (x : Int) :
    x * 1 = x :=
  Int.mul_one x

theorem misclassified_upper_cap (err total : Nat) (h : err <= total) :
    err <= total + 1 :=
  Nat.le_trans h (Nat.le_succ total)

theorem batch_norm_channel_double (c : Nat) :
    2 * c = c + c :=
  Nat.two_mul c

theorem pretrained_weights_count_three : (1 : Nat) + 1 + 1 = 3 := rfl

end BrainTumorTransferAnalysis
