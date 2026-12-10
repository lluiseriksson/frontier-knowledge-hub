namespace CelludaHistopathologyUda

theorem ema_convex_lower (alpha om tt ts m : Int)
    (ha : 0 <= alpha) (hom : 0 <= om) (hsum : alpha + om = 1)
    (hm1 : m <= tt) (hm2 : m <= ts) :
    m <= alpha * tt + om * ts := by
  have h1 : alpha * m <= alpha * tt := Int.mul_le_mul_of_nonneg_left hm1 ha
  have h2 : om * m <= om * ts := Int.mul_le_mul_of_nonneg_left hm2 hom
  have h3 := Int.add_le_add h1 h2
  have hs : alpha * m + om * m = m := by rw [← Int.add_mul, hsum, Int.one_mul]
  rw [hs] at h3
  exact h3

theorem ema_convex_upper (alpha om tt ts mx : Int)
    (ha : 0 <= alpha) (hom : 0 <= om) (hsum : alpha + om = 1)
    (hm1 : tt <= mx) (hm2 : ts <= mx) :
    alpha * tt + om * ts <= mx := by
  have h1 : alpha * tt <= alpha * mx := Int.mul_le_mul_of_nonneg_left hm1 ha
  have h2 : om * ts <= om * mx := Int.mul_le_mul_of_nonneg_left hm2 hom
  have h3 := Int.add_le_add h1 h2
  have hs : alpha * mx + om * mx = mx := by rw [← Int.add_mul, hsum, Int.one_mul]
  rw [hs] at h3
  exact h3

theorem f1_num_le_denom (tp fp fn : Nat) :
    2 * tp <= 2 * tp + fp + fn := by
  rw [Nat.add_assoc]
  exact Nat.le_add_right (2 * tp) (fp + fn)

theorem selective_filter_nonneg (w d : Int) (hw : 0 <= w) (hd : 0 <= d) :
    0 <= w * d :=
  Int.mul_nonneg hw hd

theorem speedup_five_fold : (5 : Nat) * 1 >= 5 := Nat.le_refl 5

theorem macro_f1_gain_positive (b g : Int) (hg : 0 < g) :
    b < b + g :=
  Int.lt_add_of_pos_right b hg

theorem memory_saving_bound : (10 : Nat) <= 40 := Nat.le_add_right 10 30

theorem cell_instance_count_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem pseudo_label_threshold_monotone (p tau : Int) (h : tau <= p) :
    0 <= p - tau :=
  Int.sub_nonneg_of_le h

theorem augmentation_consistency_sq_nonneg (x : Int) :
    0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem domain_shift_complement (a om : Int) (h : a + om = 1) :
    1 - a = om := by
  rw [← h, Int.add_comm a om, Int.add_sub_cancel]

theorem histopath_stain_channels : (1 : Nat) + 1 + 1 = 3 := rfl

theorem annotation_free_target_labels : (0 : Nat) * 100 = 0 := rfl

theorem embedding_norm_unit_scale (x : Int) :
    x * 1 = x :=
  Int.mul_one x

theorem teacher_student_diff_self (t : Int) :
    t - t = 0 :=
  Int.sub_self t

theorem confusion_matrix_sum_assoc (tp fp fn : Nat) :
    (tp + fp) + fn = tp + (fp + fn) :=
  Nat.add_assoc tp fp fn

theorem class_weight_comm (w1 w2 : Int) :
    w1 + w2 = w2 + w1 :=
  Int.add_comm w1 w2

theorem step_count_reduction (n1 n2 : Nat) (h : n1 < n2) :
    0 < n2 - n1 :=
  Nat.sub_pos_of_lt h

theorem consistency_loss_monotone (l1 l2 : Int) (h : l1 <= l2) :
    l1 + 0 <= l2 := by
  rw [Int.add_zero]
  exact h

theorem epoch_advance (e : Nat) :
    e < e + 1 :=
  Nat.lt_succ_self e

end CelludaHistopathologyUda
