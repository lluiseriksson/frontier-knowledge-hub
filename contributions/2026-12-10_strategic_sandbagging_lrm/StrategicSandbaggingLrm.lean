namespace StrategicSandbaggingLrm

theorem reward_bounds_zero_one (r : Int) (h0 : 0 <= r) (h1 : r <= 1) :
    0 <= (1 - r) * r + 0 := by
  rw [Int.add_zero]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le h1) h0

theorem sandbag_reward_nonneg (b r : Int) (hb : 0 <= b) (hr : r <= 1) :
    0 <= b * (1 - r) :=
  Int.mul_nonneg hb (Int.sub_nonneg_of_le hr)

theorem zero_accuracy_zeroes_reward (r : Int) :
    0 * (1 - r) = 0 :=
  Int.zero_mul (1 - r)

theorem checkpoint_reward_scale (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem consensus_gate_budget (g rho : Int) (h : g <= rho) :
    0 <= rho - g :=
  Int.sub_nonneg_of_le h

theorem baseline_utility_floor (s s0 : Int) (h : s0 <= s) :
    0 <= s - s0 :=
  Int.sub_nonneg_of_le h

theorem benign_convex_weights (l1 l2 : Int) (h : l1 + l2 = 1) :
    1 - l1 = l2 := by
  rw [← h, Int.add_comm l1 l2, Int.add_sub_cancel]

theorem bernoulli_cue_count_le_total (k m : Nat) (h : k <= m) :
    0 <= m - k := by
  have _h := h
  exact Nat.zero_le (m - k)

theorem majority_threshold_positive (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem kl_penalty_reduces_step (u k : Int) (hk : 0 <= k) :
    u - k <= u := by
  rw [Int.sub_eq_add_neg]
  have hn : -k <= 0 := Int.neg_nonpos_of_nonneg hk
  have hs := Int.add_le_add_left hn u
  rw [Int.add_zero] at hs
  exact hs

theorem detection_rate_gap_pos (tp fp : Int) (h : fp < tp) :
    0 < tp - fp :=
  Int.sub_pos_of_lt h

theorem fisher_precond_pos (f beta : Int) (hf : 0 <= f) (hb : 0 <= beta) :
    0 < 1 + beta * f :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_right (Int.mul_nonneg hb hf))

theorem reasoning_penalty_monotone (r1 r2 : Int) (h : r1 <= r2) :
    1 - r2 <= 1 - r1 :=
  Int.sub_le_sub_left h 1

theorem cue_subset_partition (k1 k2 m : Nat) (h : k1 + k2 = m) :
    k1 <= m := by
  have hle : k1 <= k1 + k2 := Nat.le_add_right k1 k2
  rw [h] at hle
  exact hle

theorem adaptive_slope_pos (a : Int) (ha : 0 < a) :
    0 < a + a :=
  Int.add_pos ha ha

theorem weight_norm_unit (r : Int) :
    r + (1 - r) = 1 := by
  rw [Int.add_comm r (1 - r), Int.sub_add_cancel]

theorem prior_prob_sum_complement (p0 p1 : Int) (h : p0 + p1 = 1) :
    p1 + p0 = 1 := by
  rw [Int.add_comm]
  exact h

theorem batch_eval_count_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem zero_kl_exact_step (u : Int) :
    u - 0 = u :=
  Int.sub_zero u

theorem underperformance_self_gap (s : Int) :
    s - s = 0 :=
  Int.sub_self s

end StrategicSandbaggingLrm
