namespace StreamJitDuplexVideo

theorem remaining_latency_le_baseline (c d : Int) (hd : 0 <= d) :
    c - d <= c := by
  have h1 := Int.sub_le_sub_right (Int.le_add_of_nonneg_right hd : c <= c + d) d
  rw [Int.add_sub_cancel] at h1
  exact h1

theorem remaining_latency_strict_drop (c d : Int) (hd : 0 < d) :
    c - d < c := by
  have h1 : c < c + d := Int.lt_add_of_pos_right c hd
  have h2 := Int.sub_lt_sub_right h1 d
  rw [Int.add_sub_cancel] at h2
  exact h2

theorem dp_transition_mass_conservation (a0 a1 p q : Int)
    (hpq : p + q = 1) :
    q * a0 + (q * a1 + p * a0) + p * a1 = a0 + a1 := by
  have h0 : q * a0 + p * a0 = (p + q) * a0 := by
    rw [Int.add_mul, Int.add_comm]
  have h1 : q * a1 + p * a1 = (p + q) * a1 := by
    rw [Int.add_mul, Int.add_comm]
  have har : q * a0 + (q * a1 + p * a0) + p * a1 = (q * a0 + p * a0) + (q * a1 + p * a1) := by ac_rfl
  rw [har, h0, h1, hpq, Int.one_mul, Int.one_mul]

theorem dp_window_off_preserves_nonneg (one_minus_p a : Int)
    (h1 : 0 <= one_minus_p) (h2 : 0 <= a) :
    0 <= one_minus_p * a :=
  Int.mul_nonneg h1 h2

theorem dp_matched_advance_nonneg (a0 a1 om_p p : Int)
    (hom : 0 <= om_p) (hp : 0 <= p) (ha0 : 0 <= a0) (ha1 : 0 <= a1) :
    0 <= om_p * a1 + p * a0 :=
  Int.add_nonneg (Int.mul_nonneg hom ha1) (Int.mul_nonneg hp ha0)

theorem matching_window_start_le_end (e t d : Nat) (h1 : e <= t) (h2 : t <= e + d) :
    e <= e + d :=
  Nat.le_trans h1 h2

theorem rfr_counts_bounded (good total : Nat) (h : good <= total) :
    0 <= total - good := by
  have _h := h
  exact Nat.zero_le (total - good)

theorem no_event_zero_trigger (h t a : Nat) (hh : h = 0) (ht : t = 0) (ha : a = 0) :
    h = t ∧ t = a := by
  rw [hh, ht, ha]
  exact And.intro rfl rfl

theorem causal_notification_delay (e t : Nat) (h : e <= t) :
    0 <= t - e := by
  have _h := h
  exact Nat.zero_le (t - e)

theorem base_loss_weights_nonneg (ls le_v ws we : Int)
    (hls : 0 <= ls) (hle : 0 <= le_v) (hws : 0 <= ws) (hwe : 0 <= we) :
    0 <= ws * ls + we * le_v :=
  Int.add_nonneg (Int.mul_nonneg hws hls) (Int.mul_nonneg hwe hle)

theorem state_event_logit_sum (u s : Int) :
    u + s = s + u :=
  Int.add_comm u s

theorem candidate_answer_ready_before_trigger (tc tt : Nat) (h : tc < tt) :
    0 < tt - tc :=
  Nat.sub_pos_of_lt h

theorem request_sequence_len_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem latency_zero_floor_idempotent : (0 : Int) - 0 = 0 := rfl

theorem probability_complement_cancel (p q : Int) (h : p + q = 1) :
    1 - q = p := by
  rw [← h, Int.add_sub_cancel]

theorem duplex_two_streams : (1 : Nat) + 1 = 2 := rfl

theorem bounded_window_duration (d1 d2 : Nat) (h : d1 <= d2) :
    d1 <= d2 + 1 :=
  Nat.le_trans h (Nat.le_succ d2)

theorem precompute_step_advance (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem event_count_conservation (h missed : Nat) :
    (h + missed) - missed = h :=
  Nat.add_sub_cancel h missed

theorem recurrent_events_pair_add (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

end StreamJitDuplexVideo
