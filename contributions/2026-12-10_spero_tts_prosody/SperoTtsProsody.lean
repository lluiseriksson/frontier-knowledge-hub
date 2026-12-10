namespace SperoTtsProsody

theorem naturalness_weights_unit_sum :
    (6 : Int) + 6 + 5 + 3 = 20 := rfl

theorem grpo_centered_advantage_sum (r1 r2 r3 r4 m : Int)
    (h : r1 + r2 + r3 + r4 = 4 * m) :
    (r1 - m) + (r2 - m) + (r3 - m) + (r4 - m) = 0 := by
  have h4 : 4 * m = m + m + m + m := by
    have ht : (4 : Int) = 2 + 2 := rfl
    rw [ht, Int.add_mul, Int.two_mul]
    ac_rfl
  rw [h4] at h
  simp only [Int.sub_eq_add_neg]
  have g :
      r1 + -m + (r2 + -m) + (r3 + -m) + (r4 + -m) =
      (r1 + r2 + r3 + r4) + (-m + -m + -m + -m) := by ac_rfl
  rw [g, h]
  have g2 :
      m + m + m + m + (-m + -m + -m + -m) =
      (m + -m) + (m + -m) + (m + -m) + (m + -m) := by ac_rfl
  rw [g2, Int.add_right_neg, Int.add_zero, Int.add_zero, Int.add_zero]

theorem wiseft_endpoint_zero (w0 dw : Int) :
    w0 + 0 * dw = w0 := by
  rw [Int.zero_mul, Int.add_zero]

theorem wiseft_endpoint_one (w0 dw : Int) :
    w0 + 1 * dw = w0 + dw := by
  rw [Int.one_mul]

theorem prosody_clip_bracket : (-7 : Int) <= 7 := Int.le.intro 14 rfl

theorem pause_penalty_nonneg (st gp : Int) (hs : 0 <= st) (hg : 0 <= gp) :
    0 <= st + gp :=
  Int.add_nonneg hs hg

theorem int32_overflow_threshold_pos : (0 : Nat) < 2 ^ 31 := Nat.pow_pos (Nat.zero_lt_succ 1)

theorem group_size_positive (g : Nat) (hg : 1 <= g) :
    0 < g :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hg

theorem chunk_length_floor : (120 : Nat) < 128 :=
  Nat.lt_succ_of_le (Nat.le_add_right 120 7)

theorem multi_stream_count_six : (1 : Nat) + 5 = 6 := rfl

theorem forensic_penalty_nonpos (c : Int) (hc : 0 <= c) :
    -c <= 0 :=
  Int.neg_nonpos_of_nonneg hc

theorem total_reward_sum_comm (rf rp : Int) :
    rf + rp = rp + rf :=
  Int.add_comm rf rp

theorem dpo_margin_gap (dp dm : Int) (h : dm <= dp) :
    0 <= dp - dm :=
  Int.sub_nonneg_of_le h

theorem sequence_step_monotone (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem zero_stall_count (n : Int) (hn : n = 0) :
    22 * n = 0 := by
  rw [hn, Int.mul_zero]

theorem chunk_dp_diff_sq_nonneg (l lbar : Int) :
    0 <= (l - lbar) * (l - lbar) := by
  cases Int.le_total 0 (l - lbar) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -(l - lbar) := Int.neg_nonneg_of_nonpos h
    have hm : (-(l - lbar)) * (-(l - lbar)) = (l - lbar) * (l - lbar) := by
      simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem speech_frame_count_pos (f : Nat) : 0 < f + 1 := Nat.zero_lt_succ f

theorem clip_upper_slack (x hi : Int) (h : x <= hi) :
    0 <= hi - x :=
  Int.sub_nonneg_of_le h

theorem prosody_weight_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem identity_ratio_baseline : (1 : Int) - 1 = 0 := rfl

end SperoTtsProsody
