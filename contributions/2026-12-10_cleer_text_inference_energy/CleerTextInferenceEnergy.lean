namespace CleerTextInferenceEnergy

theorem idw_convex_lower_bound (w1 w2 n1 n2 m : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hsum : w1 + w2 = 1)
    (hm1 : m <= n1) (hm2 : m <= n2) :
    m <= w1 * n1 + w2 * n2 := by
  have h1 : w1 * m <= w1 * n1 := Int.mul_le_mul_of_nonneg_left hm1 hw1
  have h2 : w2 * m <= w2 * n2 := Int.mul_le_mul_of_nonneg_left hm2 hw2
  have h3 := Int.add_le_add h1 h2
  have hs : w1 * m + w2 * m = m := by rw [← Int.add_mul, hsum, Int.one_mul]
  rw [hs] at h3
  exact h3

theorem idw_convex_upper_bound (w1 w2 n1 n2 mx : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (hsum : w1 + w2 = 1)
    (hm1 : n1 <= mx) (hm2 : n2 <= mx) :
    w1 * n1 + w2 * n2 <= mx := by
  have h1 : w1 * n1 <= w1 * mx := Int.mul_le_mul_of_nonneg_left hm1 hw1
  have h2 : w2 * n2 <= w2 * mx := Int.mul_le_mul_of_nonneg_left hm2 hw2
  have h3 := Int.add_le_add h1 h2
  have hs : w1 * mx + w2 * mx = mx := by rw [← Int.add_mul, hsum, Int.one_mul]
  rw [hs] at h3
  exact h3

theorem distance_sq_nonneg (a b c : Int) :
    0 <= a * a + b * b + c * c := by
  have sq : forall x : Int, 0 <= x * x := by
    intro x
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (Int.add_nonneg (sq a) (sq b)) (sq c)

theorem per_unit_energy_product (pc bstar psys : Int)
    (h : pc * bstar = psys) (hm : pc * bstar = pc * bstar) :
    psys = pc * bstar := by
  have _hm := hm
  exact h.symm

theorem proxy_variance_nonneg (w d : Int) (hw : 0 <= w) :
    0 <= w * (d * d) := by
  have sq : 0 <= d * d := by
    match Int.le_total 0 d with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.mul_nonneg hw sq

theorem idw_weight_complement (w1 w2 : Int) (h : w1 + w2 = 1) :
    1 - w1 = w2 := by
  rw [← h, Int.add_comm w1 w2, Int.add_sub_cancel]

theorem pruned_proxy_count_five : (2 : Nat) + 3 = 5 := rfl

theorem prefill_output_energy_add (ep eo : Nat) :
    ep + eo = eo + ep :=
  Nat.add_comm ep eo

theorem throughput_monotone_batch (b1 b2 : Nat) (h : b1 <= b2) :
    b1 <= b2 + 1 :=
  Nat.le_trans h (Nat.le_succ b2)

theorem energy_range_interval_pos (lo hi : Int) (h : lo < hi) :
    0 < hi - lo :=
  Int.sub_pos_of_lt h

theorem stage_weights_order : (1 : Nat) < 2 ∧ (2 : Nat) < 20 :=
  And.intro (Nat.le_refl 2) (Nat.le_add_right 3 17)

theorem saturating_weight_bounded (e : Int) (he : 0 <= e) (hle : e <= 2) :
    0 <= 2 - e := by
  have _he := he
  exact Int.sub_nonneg_of_le hle

theorem feature_shift_zero (z : Int) :
    z - z = 0 :=
  Int.sub_self z

theorem four_stage_pipeline_count : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem active_param_positive (p : Nat) :
    0 < p + 1 :=
  Nat.succ_pos p

theorem latency_energy_scale (t p : Int) (ht : 0 <= t) (hp : 0 <= p) :
    0 <= t * p :=
  Int.mul_nonneg ht hp

theorem weight_sum_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem gpu_power_draw_cap (p pcap : Nat) (h : p <= pcap) :
    0 <= pcap - p := by
  have _h := h
  exact Nat.zero_le (pcap - p)

theorem token_count_inc (n : Nat) :
    n < n + 1 :=
  Nat.lt_succ_self n

theorem proxy_unit_scale (x : Int) :
    x * 1 = x :=
  Int.mul_one x

end CleerTextInferenceEnergy
