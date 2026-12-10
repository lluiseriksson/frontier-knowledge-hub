namespace PomdpAssetDefense

theorem belief_simplex_sum_two (b0 b1 : Int)
    (_h0 : 0 <= b0) (h1 : 0 <= b1) (hs : b0 + b1 = 1) :
    b0 <= 1 := by
  rw [<- hs]
  exact Int.le_add_of_nonneg_right h1

theorem bayes_evidence_positive (o0 b0 o1 b1 : Int)
    (ho0 : 0 < o0) (hb0 : 0 < b0) (ho1 : 0 <= o1) (hb1 : 0 <= b1) :
    0 < o0 * b0 + o1 * b1 :=
  Int.lt_of_lt_of_le (Int.mul_pos ho0 hb0)
    (Int.le_add_of_nonneg_right (Int.mul_nonneg ho1 hb1))

theorem defense_cost_nonneg (leak c n : Int)
    (hl : 0 <= leak) (hc : 0 <= c) (hn : 0 <= n) :
    0 <= leak + c * n :=
  Int.add_nonneg hl (Int.mul_nonneg hc hn)

theorem objective_j_nonpos (loss : Int) (hl : 0 <= loss) :
    -loss <= 0 :=
  Int.neg_nonpos_of_nonneg hl

theorem transition_stochastic_row (p0 p1 : Int) (h : p0 + p1 = 1) :
    1 - p0 = p1 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem history_length_monotone (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem action_observation_offset (o a : Nat) (h : a + 1 = o) :
    o - a = 1 := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem intercept_launch_cost (c n : Int) (hc : 0 <= c) (hn : 0 <= n) :
    0 <= c * n :=
  Int.mul_nonneg hc hn

theorem asset_value_positive (v : Int) (hv : 0 < v) :
    0 <= v :=
  Int.le_of_lt hv

theorem posterior_ratio_preservation (b1 b0 : Int) (h : b0 < b1) :
    0 < b1 - b0 :=
  Int.sub_pos_of_lt h

theorem likelihood_product_nonneg (o p : Int) (ho : 0 <= o) (hp : 0 <= p) :
    0 <= o * p :=
  Int.mul_nonneg ho hp

theorem horizon_steps_positive (t : Nat) : 0 < t + 1 := Nat.zero_lt_succ t

theorem sensor_noise_nonneg (e : Int) (he : 0 <= e) :
    0 <= e + 0 := by
  rw [Int.add_zero]
  exact he

theorem expected_leak_additivity (l1 l2 : Int) :
    l1 + l2 = l2 + l1 :=
  Int.add_comm l1 l2

theorem world_model_rollout_assoc (t1 t2 t3 : Nat) :
    (t1 + t2) + t3 = t1 + (t2 + t3) :=
  Nat.add_assoc t1 t2 t3

theorem particle_weight_zero_discard (w : Int) : 0 * w = 0 := Int.zero_mul w

theorem threat_state_count_pos (s : Nat) (hs : 1 <= s) :
    0 < s :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hs

theorem exact_belief_match_zero (b bh : Int) (h : b = bh) :
    b - bh = 0 := by
  rw [h, Int.sub_self]

theorem marginal_belief_partition (a b tot : Nat) (h : a + b = tot) :
    tot - a = b := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem no_launch_zero_penalty (c : Int) : c * 0 = 0 := Int.mul_zero c

end PomdpAssetDefense
