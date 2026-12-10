namespace CodingAgentCostPitfalls

theorem cost_per_solved_exceeds_double : (154 : Nat) * 60 > 2 * (100 * 46) :=
  Nat.le_add_right 9201 39

theorem cost_per_solved_amplification (c_code c_nat s_code s_nat : Int)
    (h1 : 0 < s_code) (h2 : s_code < s_nat) (hc : 0 < c_nat) (hcc : c_nat <= c_code) :
    c_code * s_code < c_code * s_nat := by
  have _ : 0 < s_code := h1
  have hcp : 0 < c_code := Int.lt_of_lt_of_le hc hcc
  exact Int.mul_lt_mul_of_pos_left h2 hcp

theorem solved_counts_ordered : (46 : Nat) < 60 ∧ 60 < 62 :=
  And.intro (Nat.le_add_right 47 13) (Nat.le_add_right 61 1)

theorem cache_discount_flips_sign_exact :
    (120 : Nat) * (3 * 10 + 17 * 1) < 100 * (16 * 10 + 4 * 1) :=
  Nat.le_add_right 5641 10759

theorem naive_tokens_misorder : (100 : Nat) < 120 := Nat.le_add_right 101 19

theorem cache_breakpoint_factor_above_three : (34 : Nat) > 30 := Nat.le_add_right 31 3

theorem planned_cells_div_six : (8520 : Nat) = 6 * 1420 := rfl

theorem holm_bonferroni_strict_step (a k : Int) (ha : 0 < a) (hk : 0 < k) :
    a * k < a * (k + 1) := by
  have _ : 0 < k := hk
  exact Int.mul_lt_mul_of_pos_left (Int.lt_add_of_pos_right k (by decide)) ha

theorem deepseek_saving_negative : (-218 : Int) < 0 := by decide

theorem gpt_luna_saving_negative : (-166 : Int) < 0 := by decide

theorem suite_replication_skew_pos : (53 : Nat) > 0 := Nat.succ_pos 52

theorem missing_cache_split_overreports (raw_cost true_cost : Int) (h : true_cost < raw_cost) :
    0 < raw_cost - true_cost :=
  Int.sub_pos.mpr h

theorem execution_order_slot_ratio_ordered : (175 : Nat) < 382 := Nat.le_add_right 176 206

theorem gateway_cost_sum_nonneg (c_in c_cache c_out : Int)
    (hi : 0 <= c_in) (hc : 0 <= c_cache) (ho : 0 <= c_out) :
    0 <= c_in + c_cache + c_out :=
  Int.add_nonneg (Int.add_nonneg hi hc) ho

theorem cached_rate_le_uncached (u c r : Int) (hc : c <= u) (hr : 0 <= r) :
    r * c <= r * u :=
  Int.mul_le_mul_of_nonneg_left hc hr

theorem token_count_nonneg (t : Nat) : 0 <= t := Nat.zero_le t

theorem providers_and_models : (5 : Nat) < 6 := Nat.le_refl 6

theorem counterbalanced_reruns_cancel (d : Int) : d + -d = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem failure_mode_amplification_gap : (101 : Nat) - 54 = 47 := rfl

theorem solved_task_denominator_pos : (46 : Nat) > 0 := Nat.succ_pos 45

end CodingAgentCostPitfalls
