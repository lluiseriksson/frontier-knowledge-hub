namespace RagorCtOrganEvidence

theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem cauchy_schwarz_two_dim (u1 u2 v1 v2 : Int) :
    (u1 * v1 + u2 * v2) * (u1 * v1 + u2 * v2) <= (u1 * u1 + u2 * u2) * (v1 * v1 + v2 * v2) := by
  have hd : 0 <= (u1 * v2 - u2 * v1) * (u1 * v2 - u2 * v1) := int_sq_nonneg (u1 * v2 - u2 * v1)
  have hlag :
      (u1 * u1 + u2 * u2) * (v1 * v1 + v2 * v2) =
      (u1 * v1 + u2 * v2) * (u1 * v1 + u2 * v2) + (u1 * v2 - u2 * v1) * (u1 * v2 - u2 * v1) := by
    have hinv : -((u1 * v2) * (u2 * v1)) + (u1 * v2) * (u2 * v1) = 0 := by
      rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
    have hc1 : (u1 * v1) * (u2 * v2) = (u1 * v2) * (u2 * v1) := by ac_rfl
    have hc2 : (u2 * v2) * (u1 * v1) = (u1 * v2) * (u2 * v1) := by ac_rfl
    have hc3 : (u2 * v1) * (u1 * v2) = (u1 * v2) * (u2 * v1) := by ac_rfl
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul, Int.neg_neg]
    rw [hc1, hc2, hc3]
    have hlhs :
        (u1 * u1 * (v1 * v1) + u1 * u1 * (v2 * v2)) + (u2 * u2 * (v1 * v1) + u2 * u2 * (v2 * v2)) =
        ((u1 * v1) * (u1 * v1) + (u2 * v2) * (u2 * v2)) + ((u1 * v2) * (u1 * v2) + (u2 * v1) * (u2 * v1)) := by
      ac_rfl
    have hrhs :
        ((u1 * v1) * (u1 * v1) + (u1 * v2) * (u2 * v1) + ((u1 * v2) * (u2 * v1) + (u2 * v2) * (u2 * v2))) +
          ((u1 * v2) * (u1 * v2) + -((u1 * v2) * (u2 * v1)) + (-((u1 * v2) * (u2 * v1)) + (u2 * v1) * (u2 * v1))) =
        (((u1 * v1) * (u1 * v1) + (u2 * v2) * (u2 * v2)) + ((u1 * v2) * (u1 * v2) + (u2 * v1) * (u2 * v1))) +
          ((-((u1 * v2) * (u2 * v1)) + (u1 * v2) * (u2 * v1)) + (-((u1 * v2) * (u2 * v1)) + (u1 * v2) * (u2 * v1))) := by
      ac_rfl
    rw [hlhs, hrhs, hinv, Int.add_zero, Int.add_zero]
  rw [hlag]
  exact Int.le_add_of_nonneg_right hd

theorem mse_loss_nonneg (a b c : Int) :
    0 <= a * a + b * b + c * c :=
  Int.add_nonneg (Int.add_nonneg (int_sq_nonneg a) (int_sq_nonneg b)) (int_sq_nonneg c)

theorem top1_argmax_gap (s_star s_alt : Int) (h : s_alt < s_star) :
    0 < s_star - s_alt :=
  Int.sub_pos_of_lt h

theorem router_dim_concat (dg d_o de dhi dht : Nat) :
    dg + d_o + de + dhi + dht = dht + dhi + de + d_o + dg := by
  ac_rfl

theorem organ_count_nonneg (k : Nat) :
    0 <= k :=
  Nat.zero_le k

theorem cosine_denom_pos (u1 u2 : Int) (hu : 0 < u1) (hv : 0 < u2) :
    0 < u1 * u2 :=
  Int.mul_pos hu hv

theorem retrieval_pool_subset (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem dual_modality_sum (s1 s2 : Int) (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 + s2 :=
  Int.add_nonneg h1 h2

theorem reranker_score_monotone (r1 r2 d : Int) (h : r1 <= r2) :
    r1 + d <= r2 + d :=
  Int.add_le_add_right h d

theorem feature_projection_dim_pos (d : Nat) :
    0 < d + 1 :=
  Nat.succ_pos d

theorem rl_reward_shift (r1 r2 b : Int) (h : r1 <= r2) :
    r1 - b <= r2 - b :=
  Int.sub_le_sub_right h b

theorem patient_case_batch (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem candidate_margin_add (m1 m2 : Int) (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= m1 + m2 :=
  Int.add_nonneg h1 h2

theorem zero_residual_mse (r : Int) :
    r - r = 0 :=
  Int.sub_self r

theorem anatomical_region_index (i n : Nat) (h : i < n) :
    i + 1 <= n :=
  h

theorem sentence_token_budget (t1 t2 t3 : Nat) :
    (t1 + t2) + t3 = t1 + (t2 + t3) :=
  Nat.add_assoc t1 t2 t3

theorem visual_embedding_norm_nonneg (x1 x2 x3 : Int) :
    0 <= x1 * x1 + x2 * x2 + x3 * x3 :=
  mse_loss_nonneg x1 x2 x3

theorem evidence_match_symmetry (a b c : Int) (h1 : a = c) (h2 : b = c) :
    a = b := by
  rw [h1, h2]

theorem organ_query_unit_step : (1 : Nat) + 0 = 1 := rfl

end RagorCtOrganEvidence
