namespace Pisae3dPartConcepts

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem top_k_sparsity_bound (act k m : Nat) (h1 : act <= k) (h2 : k <= m) :
    act <= m :=
  Nat.le_trans h1 h2

theorem l1_simplex_diff_upper_two (p1 p2 : Int)
    (hp1 : 0 <= p1) (hp2 : 0 <= p2) (h1 : p1 <= 1) (h2 : p2 <= 1) :
    p1 + p2 <= 2 := by
  have _hp1 := hp1
  have _hp2 := hp2
  exact Int.add_le_add h1 h2

theorem normalized_profile_nonneg (s n : Int) (hs : 0 <= s) (hn : 0 <= n) :
    0 <= s * n :=
  Int.mul_nonneg hs hn

theorem concept_dictionary_dim_pos (m : Nat) : 0 < m + 1 := Nat.zero_lt_succ m

theorem token_count_l_pos (l : Nat) (hl : 1 <= l) :
    0 < l :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hl

theorem encoder_decoder_reconstruction_sq (z zh : Int) :
    0 <= (z - zh) * (z - zh) :=
  sq_nonneg (z - zh)

theorem sparsity_active_complement (k m : Nat) (h : k <= m) :
    (m - k) + k = m :=
  Nat.sub_add_cancel h

theorem pairwise_contrast_symmetric (a b : Int) :
    (a - b) * (a - b) = (b - a) * (b - a) := by
  have g : a - b = -(b - a) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [g]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem dead_feature_zero_activation (w : Int) : w * 0 = 0 := Int.mul_zero w

theorem simplex_sum_unit (q1 q2 : Int) (h : q1 + q2 = 1) :
    1 - q1 = q2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem concentration_weight_nonneg (wd hq : Int) (hw : 0 <= wd) (hh : 0 <= hq) :
    0 <= wd * hq :=
  Int.mul_nonneg hw hh

theorem part_mask_positive_gap (sp sn : Int) (h : sn < sp) :
    0 < sp - sn :=
  Int.sub_pos_of_lt h

theorem identical_concept_zero_delta (p : Int) :
    p - p = 0 :=
  Int.sub_self p

theorem feature_projection_comm (w z : Int) :
    w * z = z * w :=
  Int.mul_comm w z

theorem multimodal_part_sum (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem entropy_normalization_pos (m : Nat) (hm : 2 <= m) :
    0 < m :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) hm

theorem bias_shift_inverse (x b : Int) :
    x + b - b = x :=
  Int.add_sub_cancel x b

theorem activation_profile_assoc (s1 s2 s3 : Int) :
    (s1 + s2) + s3 = s1 + (s2 + s3) :=
  Int.add_assoc s1 s2 s3

theorem zero_concept_entropy_zero : (0 : Int) * 1 = 0 := rfl

theorem sample_pool_cardinality_step (k : Nat) : k < k + 1 := Nat.lt_succ_self k

end Pisae3dPartConcepts
