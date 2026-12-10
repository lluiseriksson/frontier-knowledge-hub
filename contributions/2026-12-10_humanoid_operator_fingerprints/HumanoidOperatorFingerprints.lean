namespace HumanoidOperatorFingerprints

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem ema_weight_sum_one (mu : Int) :
    mu + (1 - mu) = 1 := by
  rw [Int.add_comm mu (1 - mu), Int.sub_add_cancel]

theorem ema_error_contraction_identity (mu m f : Int) :
    (mu * m + (1 - mu) * f) - f = mu * (m - f) := by
  have h1 : (1 - mu) * f - f = -mu * f := by
    rw [Int.sub_mul, Int.one_mul]
    simp only [Int.sub_eq_add_neg, Int.neg_mul]
    have g : (f + -(mu * f)) + -f = -(mu * f) + (f + -f) := by ac_rfl
    rw [g, Int.add_right_neg, Int.add_zero]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have g2 : mu * m + (1 + -mu) * f + -f = mu * m + ((1 - mu) * f - f) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [g2, h1, Int.neg_mul]

theorem reconstruction_l2_nonneg (d x : Int) :
    0 <= (d - x) * (d - x) :=
  sq_nonneg (d - x)

theorem adversarial_loss_gap (lp lm : Int) (h : lp <= lm) :
    lp - lm <= 0 :=
  Int.sub_nonpos_of_le h

theorem spatial_gcn_partition_count : (5 : Nat) + 4 = 9 := rfl

theorem operator_class_count_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem multi_scale_dilation_positive (r : Nat) : 0 < r + 1 := Nat.zero_lt_succ r

theorem skeleton_graph_symmetric (a12 a21 : Int) (h : a12 = a21) :
    a12 - a21 = 0 := by
  rw [h, Int.sub_self]

theorem temperature_csc_positive (tau : Int) (ht : 0 < tau) :
    0 <= tau :=
  Int.le_of_lt ht

theorem privacy_weight_nonneg (lam : Int) (hl : 0 <= lam) :
    0 <= 2 * lam :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hl

theorem disentangled_motion_privacy_split (em ep tot : Nat) (h : em + ep = tot) :
    tot - em = ep := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem joint_trajectory_steps_pos (t : Nat) (ht : 1 <= t) :
    0 < t :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) ht

theorem co_movement_attention_nonneg (w : Int) (hw : 0 <= w) :
    0 <= w + 0 := by
  rw [Int.add_zero]
  exact hw

theorem contrastive_margin_positive (pos neg : Int) (h : neg < pos) :
    0 < pos - neg :=
  Int.sub_pos_of_lt h

theorem decoder_feature_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_adversarial_lambda (r : Int) :
    r + 0 * 1 = r := by
  rw [Int.zero_mul, Int.add_zero]

theorem signature_distillation_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem static_adjacency_diag_zero : (0 : Int) * 0 = 0 := rfl

theorem momentum_complement_nonneg (mu : Int) (hm : mu <= 1) :
    0 <= 1 - mu :=
  Int.sub_nonneg_of_le hm

theorem dataset_operator_pair_bound (n1 n2 : Nat) (h : n1 <= n2) :
    0 <= n2 - n1 := by
  have _h := h
  exact Nat.zero_le (n2 - n1)

end HumanoidOperatorFingerprints
