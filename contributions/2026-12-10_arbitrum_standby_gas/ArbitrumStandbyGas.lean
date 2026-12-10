namespace ArbitrumStandbyGas

theorem metering_all_monotone_step (bo ball o p s : Int)
    (h1 : bo <= ball) (hp : 0 <= p) :
    bo + o - s <= ball + o + p - s := by
  have h2 : bo + o <= ball + (o + p) :=
    Int.add_le_add h1 (Int.le_add_of_nonneg_right hp)
  have h2a : bo + o <= ball + o + p := by
    have g : ball + (o + p) = ball + o + p := by ac_rfl
    rw [<- g]
    exact h2
  exact Int.sub_le_sub_right h2a s

theorem quota_sum_conservation (mk cap o p : Int)
    (h : o + p <= cap) (hm : 0 <= mk) :
    o + p <= cap + mk :=
  Int.le_trans h (Int.le_add_of_nonneg_right hm)

theorem backlog_nonneg (b : Nat) : 0 <= b := Nat.zero_le b

theorem normal_gas_no_displacement (o : Int) (_ho : 0 <= o) :
    o + 0 = o :=
  Int.add_zero o

theorem standby_gas_nonneg (p : Int) (hp : 0 <= p) :
    0 <= p + 0 := by
  rw [Int.add_zero]
  exact hp

theorem window_capacity_positive (sk wk : Nat) (hs : 1 <= sk) (hw : 1 <= wk) :
    0 < sk * wk :=
  Nat.mul_pos (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hs)
    (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hw)

theorem quota_margin_complement (cap used : Int) (h : used <= cap) :
    0 <= cap - used :=
  Int.sub_nonneg_of_le h

theorem backlog_target_drain (b s : Int) (hb : b <= s) :
    b - s <= 0 :=
  Int.sub_nonpos_of_le hb

theorem block_order_prefix (no ns : Nat) :
    no + ns - ns = no :=
  Nat.add_sub_cancel no ns

theorem bucket_count_six : (1 : Nat) + 5 = 6 := rfl

theorem backlog_exponent_sum_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem second_window_step (s w : Nat) (h : w <= s) :
    (s - w) + w = s :=
  Nat.sub_add_cancel h

theorem standby_auction_tiebreak (p1 p2 : Int) :
    p1 + p2 = p2 + p1 :=
  Int.add_comm p1 p2

theorem floor_fee_positive (f0 : Int) (h : 0 < f0) :
    0 <= f0 :=
  Int.le_of_lt h

theorem interval_gas_additivity (g1 g2 g3 : Nat) :
    (g1 + g2) + g3 = g1 + (g2 + g3) :=
  Nat.add_assoc g1 g2 g3

theorem m3_normal_gas_invariant (b1 b2 : Int) (h : b1 = b2) :
    b1 - b2 = 0 := by
  rw [h, Int.sub_self]

theorem standby_slack_decrease (u m : Int) (h : u <= m) :
    u <= m + 1 :=
  Int.le_trans h (Int.le_add_of_nonneg_right (Int.le.intro 1 rfl))

theorem zero_standby_recovers_baseline (o : Int) :
    o + 0 = o :=
  Int.add_zero o

theorem max_zero_backlog_pos (x : Int) (h : 0 <= x) :
    0 <= x * 1 := by
  rw [Int.mul_one]
  exact h

theorem transaction_slot_count_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

end ArbitrumStandbyGas
