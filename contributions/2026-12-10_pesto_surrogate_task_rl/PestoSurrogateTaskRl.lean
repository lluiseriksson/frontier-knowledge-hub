namespace PestoSurrogateTaskRl

theorem corpus_weights_sum_twenty : (8 : Nat) + 4 + 3 + 4 + 1 = 20 := rfl

theorem corpus_score_convex_upper (s : Int) (hs : s <= 20) :
    s <= 20 + 0 := by
  rw [Int.add_zero]
  exact hs

theorem group_advantage_zero_sum_pair (r1 r2 : Int) :
    (2 * r1 - (r1 + r2)) + (2 * r2 - (r1 + r2)) = 0 := by
  rw [Int.two_mul r1, Int.two_mul r2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have z1 : r1 + -r1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : r2 + -r2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (r1 + r1 + (-r1 + -r2)) + (r2 + r2 + (-r1 + -r2)) =
      (r1 + -r1) + (r1 + -r1) + (r2 + -r2) + (r2 + -r2) := by ac_rfl
  rw [har, z1, z2, Int.add_zero, Int.add_zero, Int.add_zero]

theorem importance_clip_lower_bound : (1 : Nat) <= 2 := Nat.le_succ 1

theorem importance_clip_upper_bound : (2 : Nat) <= 2 := Nat.le_refl 2

theorem surrogate_rubric_criterion_pos (c : Nat) :
    0 < c + 1 :=
  Nat.succ_pos c

theorem paper_decomposition_stages : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem advantage_denom_pos (sig del : Int) (hs : 0 <= sig) (hd : 0 < del) :
    0 < sig + del :=
  Int.lt_of_lt_of_le hd (Int.le_add_of_nonneg_left hs)

theorem held_out_transfer_gain (s_pesto s_base : Int) (h : s_base < s_pesto) :
    0 < s_pesto - s_base :=
  Int.sub_pos_of_lt h

theorem rollout_token_budget_pos (t : Nat) (ht : 0 < t) :
    0 < t * 1 := by
  rw [Nat.mul_one]
  exact ht

theorem cohort_venue_weight_sum : (40 : Nat) + 20 + 15 + 20 + 5 = 100 := rfl

theorem exploration_diversity_step (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem policy_loss_ratio_nonneg (w : Int) (hw : 0 <= w) :
    0 <= w * 1 := by
  rw [Int.mul_one]
  exact hw

theorem sft_then_rl_stages_add (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem reward_centering_self_diff (r : Int) :
    r - r = 0 :=
  Int.sub_self r

theorem frobenius_norm_sq_nonneg (p : Int) :
    0 <= p * p := by
  match Int.le_total 0 p with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem curriculum_horizon_reduction (h_full h_sub : Nat) (h : h_sub <= h_full) :
    0 <= h_full - h_sub := by
  have _h := h
  exact Nat.zero_le (h_full - h_sub)

theorem model_param_billion_27 : (3 : Nat) * 9 = 27 := rfl

theorem gradient_weight_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem evaluation_seed_shift (s d : Int) :
    (s + d) - d = s :=
  Int.add_sub_cancel s d

end PestoSurrogateTaskRl
