namespace Pix2MemVisualMemories

theorem dual_reward_convex_lower (lam om sm sv m : Int)
    (hl : 0 <= lam) (hom : 0 <= om) (hsum : lam + om = 1)
    (hm1 : m <= sm) (hm2 : m <= sv) :
    m <= lam * sm + om * sv := by
  have h1 : lam * m <= lam * sm := Int.mul_le_mul_of_nonneg_left hm1 hl
  have h2 : om * m <= om * sv := Int.mul_le_mul_of_nonneg_left hm2 hom
  have h3 := Int.add_le_add h1 h2
  have hsum_m : lam * m + om * m = m := by
    rw [← Int.add_mul, hsum, Int.one_mul]
  rw [hsum_m] at h3
  exact h3

theorem dual_reward_convex_upper (lam om sm sv mx : Int)
    (hl : 0 <= lam) (hom : 0 <= om) (hsum : lam + om = 1)
    (hm1 : sm <= mx) (hm2 : sv <= mx) :
    lam * sm + om * sv <= mx := by
  have h1 : lam * sm <= lam * mx := Int.mul_le_mul_of_nonneg_left hm1 hl
  have h2 : om * sv <= om * mx := Int.mul_le_mul_of_nonneg_left hm2 hom
  have h3 := Int.add_le_add h1 h2
  have hsum_m : lam * mx + om * mx = mx := by
    rw [← Int.add_mul, hsum, Int.one_mul]
  rw [hsum_m] at h3
  exact h3

theorem grpo_centering_zero_sum_pair (r1 r2 : Int) :
    (2 * r1 - (r1 + r2)) + (2 * r2 - (r1 + r2)) = 0 := by
  rw [Int.two_mul r1, Int.two_mul r2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have har : (r1 + r1 + (-r1 + -r2)) + (r2 + r2 + (-r1 + -r2)) =
      (r1 + -r1) + (r1 + -r1) + (r2 + -r2) + (r2 + -r2) := by ac_rfl
  have z1 : r1 + -r1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : r2 + -r2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, z1, z2, Int.add_zero, Int.add_zero, Int.add_zero]

theorem grpo_clip_le_unclipped (rho clip_rho adv : Int)
    (h1 : clip_rho <= rho) (hadv : 0 <= adv) :
    clip_rho * adv <= rho * adv :=
  Int.mul_le_mul_of_nonneg_right h1 hadv

theorem grpo_clip_lower_bound (one eps : Int) (heps : 0 <= eps) :
    one - eps <= one := by
  have h1 := Int.sub_le_sub_right (Int.le_add_of_nonneg_right heps : one <= one + eps) eps
  rw [Int.add_sub_cancel] at h1
  exact h1

theorem grpo_clip_upper_bound (one eps : Int) (heps : 0 <= eps) :
    one <= one + eps :=
  Int.le_add_of_nonneg_right heps

theorem dual_weight_complement (lam om : Int) (h : lam + om = 1) :
    1 - lam = om := by
  rw [← h, Int.add_comm lam om, Int.add_sub_cancel]

theorem variance_term_nonneg (d : Int) :
    0 <= d * d := by
  match Int.le_total 0 d with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem token_savings_strict (t_base t_mem : Nat) (h : t_mem < t_base) :
    0 < t_base - t_mem :=
  Nat.sub_pos_of_lt h

theorem qa_accuracy_improvement (s_base s_mem : Int) (h : s_base < s_mem) :
    0 < s_mem - s_base :=
  Int.sub_pos_of_lt h

theorem photo_history_graph_edges (n : Nat) :
    n <= n + 1 :=
  Nat.le_succ n

theorem episodic_connection_symm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem context_enrichment_len_ge (c_raw c_ctx : Nat) (h : c_raw <= c_ctx) :
    c_raw <= c_ctx + 1 :=
  Nat.le_trans h (Nat.le_succ c_ctx)

theorem group_size_positive (g : Nat) :
    0 < g + 1 :=
  Nat.succ_pos g

theorem ratio_unit_at_onpolicy (a : Int) :
    1 * a = a :=
  Int.one_mul a

theorem reward_scale_add (lam a b : Int) :
    lam * (a + b) = lam * a + lam * b :=
  Int.mul_add lam a b

theorem rollout_token_sum_assoc (t1 t2 t3 : Nat) :
    (t1 + t2) + t3 = t1 + (t2 + t3) :=
  Nat.add_assoc t1 t2 t3

theorem memory_fidelity_balance (w : Int) :
    w - w = 0 :=
  Int.sub_self w

theorem min_surrogate_symm (x y : Int) (h : x <= y) :
    x - y <= 0 :=
  Int.sub_nonpos_of_le h

theorem contextual_recall_monotone (k1 k2 : Nat) (h : k1 <= k2) :
    k1 * 1 <= k2 * 1 := by
  rw [Nat.mul_one, Nat.mul_one]
  exact h

end Pix2MemVisualMemories
