namespace EventfmStructuralPoint

theorem inter_event_telescope (t1 t2 t3 : Int) :
    (t3 - t2) + (t2 - t1) = t3 - t1 := by
  have ht2 : t2 + -t2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc, ← Int.add_assoc (-t2) t2 (-t1), Int.add_comm (-t2) t2, ht2, Int.zero_add]

theorem quantile_decoder_monotone (tau d q1 q2 : Int)
    (hd : 0 <= d) (hq : q1 <= q2) :
    tau + d * q1 <= tau + d * q2 := by
  have hm : d * q1 <= d * q2 := Int.mul_le_mul_of_nonneg_left hq hd
  exact Int.add_le_add_left hm tau

theorem quantile_step_positive (tau d q : Int) (ht : 0 <= tau) (hd : 0 <= d) (hq : 0 <= q) :
    0 <= tau + d * q :=
  Int.add_nonneg ht (Int.mul_nonneg hd hq)

theorem hawkes_branching_nonneg (g1 g2 g3 : Int)
    (h1 : 0 <= g1) (h2 : 0 <= g2) (h3 : 0 <= g3) :
    0 <= g1 + g2 + g3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem hawkes_subcritical_slack (s c : Int) (h : s < c) :
    0 < c - s :=
  Int.sub_pos_of_lt h

theorem intensity_fixed_point_pos (mu lam : Int) (h1 : 0 < mu) (h2 : mu <= lam) :
    0 < lam :=
  Int.lt_of_lt_of_le h1 h2

theorem next_event_factor_nonneg (pk fka : Int) (hp : 0 <= pk) (hf : 0 <= fka) :
    0 <= pk * fka :=
  Int.mul_nonneg hp hf

theorem joint_type_probability_sum (p1 p2 p3 : Int)
    (hp3 : 0 <= p3) (h : p1 + p2 + p3 = 1) :
    p1 + p2 <= 1 := by
  have hle : p1 + p2 <= p1 + p2 + p3 := Int.le_add_of_nonneg_right hp3
  rw [h] at hle
  exact hle

theorem sequential_state_conservation (s : Nat) :
    s + 1 = 1 + s :=
  Nat.add_comm s 1

theorem delta_bar_scaled_identity (t1 tn dbar n : Int)
    (h : n * dbar = tn - t1) :
    tn - t1 - n * dbar = 0 := by
  rw [h, Int.sub_self]

theorem time_span_nonneg (t1 t2 : Int) (h : t1 <= t2) :
    0 <= t2 - t1 :=
  Int.sub_nonneg_of_le h

theorem structural_edge_budget (e1 e2 : Nat) :
    e1 + e2 = e2 + e1 :=
  Nat.add_comm e1 e2

theorem logit_score_shift_monotone (l1 l2 c : Int) (h : l1 <= l2) :
    l1 + c <= l2 + c :=
  Int.add_le_add_right h c

theorem hawkes_self_excitation_bound (gii : Int) (h : gii < 1) :
    0 < 1 - gii :=
  Int.sub_pos_of_lt h

theorem intensity_stationarity_balance (lam mu exc : Int)
    (h : lam - exc = mu) :
    lam = mu + exc := by
  rw [← h, Int.sub_add_cancel]

theorem history_step_count_ge_two (n : Nat) (h : 2 <= n) :
    1 <= n :=
  Nat.le_trans (Nat.le_succ 1) h

theorem attention_layer_residual (z d : Int) (h : 0 <= d) :
    z <= z + d :=
  Int.le_add_of_nonneg_right h

theorem type_head_partition_pos (w1 w2 : Int) (h1 : 0 < w1) (h2 : 0 <= w2) :
    0 < w1 + w2 :=
  Int.lt_of_lt_of_le h1 (Int.le_add_of_nonneg_right h2)

theorem hawkes_root_row_monotone (r1 r2 cap : Int) (h1 : r1 <= r2) (h2 : r2 < cap) :
    r1 < cap :=
  Int.lt_of_le_of_lt h1 h2

theorem event_bijection_invertible (n : Nat) :
    (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

end EventfmStructuralPoint
