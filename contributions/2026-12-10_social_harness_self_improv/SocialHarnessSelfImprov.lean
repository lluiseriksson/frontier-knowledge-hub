namespace SocialHarnessSelfImprov

theorem counterfactual_gain_telescoping (r0 r1 r2 : Int) :
    (r1 - r0) + (r2 - r1) = r2 - r0 := by
  simp only [Int.sub_eq_add_neg]
  have g : r1 + -r0 + (r2 + -r1) = r2 + -r0 + (r1 + -r1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem counterfactual_swap_antisymm (r1 r2 : Int) :
    (r2 - r1) + (r1 - r2) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : r2 + -r1 + (r1 + -r2) = (r2 + -r2) + (-r1 + r1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem win_regression_tie_partition (w l t n : Nat) (h : w + l + t = n) :
    w <= n := by
  have h1 := Nat.le_trans (Nat.le_add_right w l) (Nat.le_add_right (w + l) t)
  rw [h] at h1
  exact h1

theorem regression_rate_complement (w l t n : Int) (h : w + l + t = n) :
    n - (w + l) = t := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem positive_win_surplus (wr rr : Int) (h : rr <= wr) :
    0 <= wr - rr :=
  Int.sub_nonneg_of_le h

theorem harness_policy_improvement_sum (d1 d2 : Int)
    (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 :=
  Int.add_nonneg h1 h2

theorem rollout_sample_size_pos (m : Nat) : 0 < m + 1 := Nat.zero_lt_succ m

theorem evaluator_reward_bounded (r rmax : Int) (h : r <= rmax) :
    0 <= rmax - r :=
  Int.sub_nonneg_of_le h

theorem linear_expectation_scaling (m r1 r2 : Int) :
    m * (r1 + r2) = m * r1 + m * r2 :=
  Int.mul_add m r1 r2

theorem scenario_count_strict_pos (n : Nat) (hn : 1 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

theorem empirical_mean_upper (s n cap : Int) (hn : 0 < n) (h : s <= n * cap) :
    0 <= n * cap - s := by
  have _hn := hn
  exact Int.sub_nonneg_of_le h

theorem net_win_balance_comm (w r : Int) :
    w - r = -r + w := by
  rw [Int.sub_eq_add_neg, Int.add_comm]

theorem tie_count_zero_gap (r1 r2 : Int) (h : r1 = r2) :
    r1 - r2 = 0 := by
  rw [h, Int.sub_self]

theorem continual_step_monotone (j0 j1 j2 : Int) (h1 : j0 <= j1) (h2 : j1 <= j2) :
    j0 <= j2 :=
  Int.le_trans h1 h2

theorem safety_floor_preserved (f r : Int) (hf : f <= r) (h0 : 0 <= f) :
    0 <= r :=
  Int.le_trans h0 hf

theorem win_rate_upper_one (w n : Int) (h : w <= n) (hn : 0 <= n) :
    w <= n + 0 := by
  have _hn := hn
  rw [Int.add_zero]
  exact h

theorem multi_turn_interaction_pairs (n : Nat) :
    n + n = 2 * n :=
  (Nat.two_mul n).symm

theorem policy_equivalence_symm (a b : Int) (h : a = b) :
    b = a :=
  h.symm

theorem non_regression_gate (d tol : Int) (h : -tol <= d) :
    0 <= d + tol := by
  have hs := Int.sub_nonneg_of_le h
  rw [Int.sub_eq_add_neg, Int.neg_neg] at hs
  exact hs

theorem harness_batch_split (n1 n2 ntot : Nat) (h : n1 + n2 = ntot) :
    ntot - n1 = n2 := by
  rw [<- h, Nat.add_comm, Nat.add_sub_cancel]

end SocialHarnessSelfImprov
