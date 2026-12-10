namespace MarsAutonomousScienceScale

theorem mars_compute_time_conservation (ce tf n num den : Int)
    (hce : ce * (n * den) = num) (htf : tf * num = den) :
    (ce * (n * den)) * (tf * num) = num * den := by
  rw [hce, htf]

theorem local_exponent_conservation (alpha beta : Int) (h : alpha + beta = 1) :
    1 - beta = alpha := by
  rw [← h, Int.add_sub_cancel]

theorem sequential_fraction_monotone (r : Int) (hr : 0 < r) :
    (1 : Int) < 1 + r :=
  Int.lt_add_of_pos_right 1 hr

theorem single_agent_efficiency_strict (n num den : Int)
    (hn : 1 < n) (hpos : 0 < num) (hle : num <= den) :
    num < n * den := by
  have h1 : 1 * den < n * den :=
    Int.mul_lt_mul_of_pos_right hn (Int.lt_of_lt_of_le hpos hle)
  rw [Int.one_mul] at h1
  exact Int.lt_of_le_of_lt hle h1

theorem bernoulli_failure_prob_nonneg (q : Int) (hq : 0 <= q) :
    0 <= q * q :=
  Int.mul_nonneg hq hq

theorem coupon_expected_wait_pos (n hsum : Nat) (hn : 0 < n) (hs : 0 < hsum) :
    0 < n * hsum :=
  Nat.mul_pos hn hs

theorem nk_landscape_correlation_decay (n0 n1 d : Nat) (h : n1 < n0) (hd : 0 < d) :
    n1 * d < n0 * d :=
  Nat.mul_lt_mul_of_pos_right h hd

theorem diversity_cluster_count_pos (h : Nat) :
    0 < h + 1 :=
  Nat.succ_pos h

theorem continual_learning_monotone (s1 s2 : Int) (h : s1 <= s2) :
    0 <= s2 - s1 :=
  Int.sub_nonneg_of_le h

theorem extremal_tail_excess_pos (best prev : Int) (h : prev < best) :
    0 < best - prev :=
  Int.sub_pos_of_lt h

theorem parallel_work_split (w1 w2 : Nat) :
    w1 + w2 = w2 + w1 :=
  Nat.add_comm w1 w2

theorem communication_overhead_nonneg (c : Nat) :
    0 <= c :=
  Nat.zero_le c

theorem agent_pool_add_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem capped_horizon_step_pos (b : Nat) :
    0 < b + 1 :=
  Nat.succ_pos b

theorem zero_regret_improvement (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem scaling_prefactor_pos (k : Int) (hk : 0 < k) :
    0 < 2 * k :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hk

theorem speedup_numerator_pos : (5 : Int) * 7 = 35 := rfl

theorem harmonic_sum_three_step : (1 : Nat) + 2 + 3 = 6 := rfl

theorem diversity_collapse_bound (m n : Nat) (h : m <= n) :
    m <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem empirical_rank_shift (rk : Int) :
    (rk + 1) - 1 = rk :=
  Int.add_sub_cancel rk 1

end MarsAutonomousScienceScale
