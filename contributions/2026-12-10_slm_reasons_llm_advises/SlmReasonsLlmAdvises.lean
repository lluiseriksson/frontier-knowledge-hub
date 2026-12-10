namespace SlmReasonsLlmAdvises

theorem cgs_sum_average_upper (s len maxv : Int)
    (hlen : 0 <= len) (h : s <= len * maxv) :
    0 <= len * maxv - s := by
  have _hlen := hlen
  exact Int.sub_nonneg_of_le h

theorem dpo_margin_monotone (b dp1 dp2 dm : Int)
    (hb : 0 <= b) (h : dp1 <= dp2) :
    b * (dp1 - dm) <= b * (dp2 - dm) :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right h dm) hb

theorem collab_cost_savings (c_col c_llm : Int) (h : c_col <= c_llm) :
    0 <= c_llm - c_col :=
  Int.sub_nonneg_of_le h

theorem advisor_feedback_tokens_add (ni na nc : Nat) :
    (ni + na) + nc = ni + (na + nc) :=
  Nat.add_assoc ni na nc

theorem sft_nll_loss_nonneg (l1 l2 : Int) (h1 : 0 <= l1) (h2 : 0 <= l2) :
    0 <= l1 + l2 :=
  Int.add_nonneg h1 h2

theorem slm_routing_cost_nonneg (n c : Int) (hn : 0 <= n) (hc : 0 <= c) :
    0 <= n * c :=
  Int.mul_nonneg hn hc

theorem preference_gap_positive (dp dm : Int) (h : dm < dp) :
    0 < dp - dm :=
  Int.sub_pos_of_lt h

theorem token_count_positive (c : Nat) :
    0 < c + 1 :=
  Nat.succ_pos c

theorem correction_stage_order (t1 t2 t3 : Nat) (h1 : t1 <= t2) (h2 : t2 <= t3) :
    t1 <= t3 :=
  Nat.le_trans h1 h2

theorem ratio_shift_invariant (a b d : Int) :
    (a + d) - (b + d) = a - b := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have hd : d + -d = 0 := by rw [Int.add_comm, Int.add_comm (-d) d, ← Int.sub_eq_add_neg, Int.sub_self]
  have heq : (a + d) + (-b + -d) = (a + -b) + (d + -d) := by ac_rfl
  rw [heq, hd, Int.add_zero]

theorem confidence_gain_shift (c1 c2 d : Int) (h : c1 <= c2) :
    c1 + d <= c2 + d :=
  Int.add_le_add_right h d

theorem llm_oracle_calls_bounded (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem step_cost_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem beta_temp_pos (b : Int) (h : 0 < b) :
    0 < 2 * b :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) h

theorem rejected_preferred_swap (dp dm : Int) :
    (dp - dm) + (dm - dp) = 0 := by
  have h1 : dm + -dm = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have h2 : dp + -dp = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc, ← Int.add_assoc (-dm) dm (-dp), Int.add_comm (-dm) dm, h1, Int.zero_add]
  exact h2

theorem reasoning_trace_steps (n : Nat) :
    n < n + 1 :=
  Nat.lt_succ_self n

theorem advice_overhead_zero (x : Int) :
    x + 0 = x :=
  Int.add_zero x

theorem token_diff_self (t : Int) :
    t - t = 0 :=
  Int.sub_self t

theorem slm_llm_pair_dim : (1 : Nat) + 1 = 2 := rfl

theorem dpo_margin_zero_diff (m : Int) :
    0 <= m - m := by
  rw [Int.sub_self]
  exact Int.le_refl 0

end SlmReasonsLlmAdvises
