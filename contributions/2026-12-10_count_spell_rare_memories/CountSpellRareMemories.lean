namespace CountSpellRareMemories

theorem sub_unit_count_weight (g : Int) :
    g < g + 1 :=
  Int.lt_succ g

theorem count_shrink_denominator_pos (g : Int) (hg : 0 <= g) :
    0 < g + 1 :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_left hg)

theorem softmax_drift_ratio_lt (n m v : Int)
    (h : (n + 1) * m < n * v) :
    0 < n * v - (n + 1) * m :=
  Int.sub_pos_of_lt h

theorem survival_bucket_remaining (b : Int) (hb : 1 <= b) :
    0 <= b - 1 :=
  Int.sub_nonneg_of_le hb

theorem bernoulli_survival_step (b1 b : Int) (h : b1 <= b) (hb : 0 <= b1) :
    b1 * b1 <= b * b :=
  Int.mul_le_mul h h hb (Int.le_trans hb h)

theorem spelling_residual_shift (ev avg : Int) :
    (ev + avg) - ev = avg := by
  rw [Int.add_comm ev avg, Int.add_sub_cancel]

theorem rare_frequency_count_pos (f : Nat) :
    0 < f + 1 :=
  Nat.succ_pos f

theorem total_count_monotone (g1 g2 : Int) (h : 0 <= g2) :
    g1 <= g1 + g2 :=
  Int.le_add_of_nonneg_right h

theorem attention_logit_margin (zmax zother : Int) (h : zother <= zmax) :
    0 <= zmax - zother :=
  Int.sub_nonneg_of_le h

theorem rms_norm_sq_nonneg (x : Int) :
    0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem memory_slot_capacity (b : Nat) :
    b < b + 1 :=
  Nat.lt_succ_self b

theorem context_window_add (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem rare_subword_length (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem gate_weighted_sum_nonneg (w r : Int) (hw : 0 <= w) (hr : 0 <= r) :
    0 <= w * r :=
  Int.mul_nonneg hw hr

theorem forgetting_decay_monotone (a1 a2 : Int) (h : a1 <= a2) :
    a1 + 1 <= a2 + 1 :=
  Int.add_le_add_right h 1

theorem key_value_outer_add (k1 k2 v : Int) :
    (k1 + k2) * v = k1 * v + k2 * v :=
  Int.add_mul k1 k2 v

theorem survival_complement (s rem b : Int) (h : s + rem = b) :
    b - s = rem := by
  rw [← h, Int.add_comm s rem, Int.add_sub_cancel]

theorem multi_head_count_assoc (h1 h2 h3 : Nat) :
    (h1 + h2) + h3 = h1 + (h2 + h3) :=
  Nat.add_assoc h1 h2 h3

theorem zero_count_trivial_read : (0 : Int) * 1 = 0 := rfl

theorem vocabulary_diff_self (v : Int) :
    v - v = 0 :=
  Int.sub_self v

end CountSpellRareMemories
