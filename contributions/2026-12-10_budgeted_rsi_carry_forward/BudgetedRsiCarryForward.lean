namespace BudgetedRsiCarryForward

theorem prefix_sum_append (prev d : Int) :
    (prev + d) - prev = d := by
  rw [Int.add_comm prev d, Int.add_sub_cancel]

theorem binary_diff_upper (yk yr : Int) (hyk : yk <= 1) (hyr : 0 <= yr) :
    yk - yr <= 1 := by
  rw [Int.sub_eq_add_neg]
  have hn : -yr <= 0 := Int.neg_nonpos_of_nonneg hyr
  have hs := Int.add_le_add hyk hn
  rw [Int.add_zero] at hs
  exact hs

theorem binary_diff_lower (yk yr : Int) (hyk : 0 <= yk) (hyr : yr <= 1) :
    -1 <= yk - yr := by
  rw [Int.sub_eq_add_neg]
  have hn : -1 <= -yr := Int.neg_le_neg hyr
  have hs := Int.add_le_add hyk hn
  rw [Int.zero_add] at hs
  exact hs

theorem recovery_after_failure (tm tr : Nat) (h : tm < tr) :
    0 < tr - tm :=
  Nat.sub_pos_of_lt h

theorem cumulative_reward_monotone (j y : Nat) :
    j <= j + y :=
  Nat.le_add_right j y

theorem horizon_budget_bound (h b : Nat) (hh : h <= b) :
    0 <= b - h := by
  have _hh := hh
  exact Nat.zero_le (b - h)

theorem ledger_weight_sum_bound (l1 l2 tot : Int)
    (hl2 : 0 <= l2) (h : l1 + l2 = tot) :
    l1 <= tot := by
  have hle : l1 <= l1 + l2 := Int.le_add_of_nonneg_right hl2
  rw [h] at hle
  exact hle

theorem transfer_gain_nonneg (keep reset : Int) (h : reset <= keep) :
    0 <= keep - reset :=
  Int.sub_nonneg_of_le h

theorem snapshot_state_step (t : Nat) :
    t < t + 1 :=
  Nat.lt_succ_self t

theorem reset_vs_keep_telescope (a b c : Int) :
    (a - b) + (b - c) = a - c := by
  have hb : b + -b = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc, ← Int.add_assoc (-b) b (-c), Int.add_comm (-b) b, hb, Int.zero_add]

theorem gate_product_zero (a : Nat) :
    a * 0 = 0 :=
  Nat.mul_zero a

theorem gate_product_one (a : Nat) :
    a * 1 = a :=
  Nat.mul_one a

theorem non_zero_ledger_denom (d : Nat) (h : 0 < d) :
    1 <= d :=
  h

theorem episode_count_add (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem failure_threshold_neg : (-1 : Int) < 0 := Int.le.intro 0 rfl

theorem carry_forward_surplus (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 :=
  Int.add_nonneg h1 h2

theorem horizon_split_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem self_improve_eval_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem compound_task_upper (y h : Nat) (hy : y <= h) :
    y <= h + 1 :=
  Nat.le_trans hy (Nat.le_succ h)

theorem zero_transfer_diff (a : Int) :
    a - a = 0 :=
  Int.sub_self a

end BudgetedRsiCarryForward
