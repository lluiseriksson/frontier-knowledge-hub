namespace CamrollModalityGrpo

theorem modality_grpo_zero_sum_pair (r1 r2 scale : Int) :
    ((2 * r1 - (r1 + r2)) * scale) + ((2 * r2 - (r1 + r2)) * scale) = 0 := by
  rw [← Int.add_mul]
  rw [Int.two_mul r1, Int.two_mul r2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have hsum : (r1 + r1 + (-r1 + -r2)) + (r2 + r2 + (-r1 + -r2)) =
      (r1 + -r1) + (r1 + -r1) + (r2 + -r2) + (r2 + -r2) := by ac_rfl
  have z1 : r1 + -r1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : r2 + -r2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [hsum, z1, z2, Int.add_zero, Int.add_zero, Int.add_zero, Int.zero_mul]

theorem positive_gap_amplifies_advantage (adv lam g : Int)
    (ha : 0 < adv) (hl : 0 < lam) (hg : 0 < g) :
    adv < adv * (1 + lam * g) := by
  have hlg : 0 < lam * g := Int.mul_pos hl hg
  have hlt : 1 < 1 + lam * g := Int.lt_add_of_pos_right 1 hlg
  have hm := Int.mul_lt_mul_of_pos_left hlt ha
  rw [Int.mul_one] at hm
  exact hm

theorem flat_gap_matches_standard_grpo (adv lam : Int) :
    adv * (1 + lam * 0) = adv := by
  rw [Int.mul_zero, Int.add_zero, Int.mul_one]

theorem visual_rate_bounded (hits steps : Nat) (h : hits <= steps) :
    0 <= steps - hits := by
  have _h := h
  exact Nat.zero_le (steps - hits)

theorem qas_per_user_exact_eighty : (17040 : Nat) = 80 * 213 := rfl

theorem good_minus_bad_positive (mg mb : Int) (h : mb < mg) :
    0 < mg - mb :=
  Int.sub_pos_of_lt h

theorem modality_weight_nonneg (lam g : Int) (hl : 0 <= lam) (hg : 0 <= g) :
    0 <= 1 + lam * g :=
  Int.add_nonneg (Int.le.intro 1 rfl) (Int.mul_nonneg hl hg)

theorem hierarchy_cost_monotone (c_txt c_cap c_img : Nat)
    (h1 : c_txt <= c_cap) (h2 : c_cap <= c_img) :
    c_txt <= c_img :=
  Nat.le_trans h1 h2

theorem trajectory_step_count_pos (t : Nat) :
    0 < t + 1 :=
  Nat.succ_pos t

theorem reward_binary_sum_complement (r : Int) :
    r + (1 - r) = 1 := by
  rw [Int.sub_eq_add_neg, Int.add_comm 1 (-r)]
  have har : r + (-r + 1) = (r + -r) + 1 := (Int.add_assoc r (-r) 1).symm
  have zr : r + -r = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, zr, Int.zero_add]

theorem escalation_savings_strict (full used : Nat) (h : used < full) :
    0 < full - used :=
  Nat.sub_pos_of_lt h

theorem photo_history_span_comm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem caption_evidence_self_diff (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem group_size_add_assoc (g1 g2 g3 : Nat) :
    (g1 + g2) + g3 = g1 + (g2 + g3) :=
  Nat.add_assoc g1 g2 g3

theorem rollout_reward_scale_one (a : Int) :
    a * 1 = a :=
  Int.mul_one a

theorem source_image_token_bound (k : Nat) :
    k <= k + 1 :=
  Nat.le_succ k

theorem retrieval_recall_monotone (r1 r2 : Nat) (h : r1 <= r2) :
    r1 <= r2 + 1 :=
  Nat.le_trans h (Nat.le_succ r2)

theorem benchmark_image_excess : (213 : Nat) < 167286 := Nat.le_add_right 214 167072

theorem multimodal_step_inc (s : Nat) :
    s < s + 1 :=
  Nat.lt_succ_self s

theorem preference_gap_antisymm (a b : Int) :
    (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have har : (a + -b) + (b + -a) = (a + -a) + (-b + b) := by ac_rfl
  have za : a + -a = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zb : -b + b = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, za, zb, Int.add_zero]

end CamrollModalityGrpo
