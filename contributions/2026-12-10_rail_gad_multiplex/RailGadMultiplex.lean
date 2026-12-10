namespace RailGadMultiplex

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem leave_one_out_weights_sum_one (a1 a2 denom : Int)
    (hd : a1 + a2 = denom) :
    denom - a1 = a2 := by
  rw [<- hd, Int.add_comm, Int.add_sub_cancel]

theorem inconsistency_norm_nonneg (d1 d2 : Int) :
    0 <= d1 * d1 + d2 * d2 :=
  Int.add_nonneg (sq_nonneg d1) (sq_nonneg d2)

theorem consistent_relation_zero_score (zr zbar : Int) (h : zr = zbar) :
    (zr - zbar) * (zr - zbar) = 0 := by
  rw [h, Int.sub_self, Int.mul_zero]

theorem row_stochastic_sum_invariant (w1 w2 w3 x : Int) (hw : w1 + w2 + w3 = 1) :
    w1 * x + w2 * x + w3 * x = x := by
  rw [<- Int.add_mul, <- Int.add_mul, hw, Int.one_mul]

theorem multiplex_layer_count_pos (r : Nat) : 0 < r + 1 := Nat.zero_lt_succ r

theorem anomaly_score_additive (s1 s2 : Int) (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 + s2 :=
  Int.add_nonneg h1 h2

theorem cross_domain_pca_dim_le (f d : Nat) (h : f <= d) :
    f <= d + 1 :=
  Nat.le_trans h (Nat.le_succ d)

theorem self_loop_degree_pos (deg : Int) (h : 0 <= deg) :
    0 < deg + 1 :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (0 : Int) < 1) (Int.le_add_of_nonneg_left h)

theorem complement_exclusion_count (r : Nat) (hr : 1 <= r) :
    r - 1 < r := by
  have hs := Nat.sub_add_cancel hr
  rw [<- hs]
  exact Nat.lt_succ_self (r - 1)

theorem attention_score_nonneg (a w : Int) (ha : 0 <= a) (hw : 0 <= w) :
    0 <= a * w :=
  Int.mul_nonneg ha hw

theorem feature_projection_linearity (x1 x2 w : Int) :
    w * (x1 + x2) = w * x1 + w * x2 :=
  Int.mul_add w x1 x2

theorem threshold_margin_nonneg (score tau : Int) (h : tau <= score) :
    0 <= score - tau :=
  Int.sub_nonneg_of_le h

theorem adjacency_symmetric_pair (aij aji : Int) (h : aij = aji) :
    aij - aji = 0 := by
  rw [h, Int.sub_self]

theorem node_embedding_norm_mono (d1 d2 extra : Int) (h : 0 <= extra) :
    d1 * d1 + d2 * d2 <= d1 * d1 + d2 * d2 + extra * extra := by
  have _h := h
  exact Int.le_add_of_nonneg_right (sq_nonneg extra)

theorem relation_weight_convex_sandwich (z lo hi a1 a2 : Int)
    (h1 : a1 * lo + a2 * lo <= z) (h2 : z <= a1 * hi + a2 * hi) :
    a1 * lo + a2 * lo <= a1 * hi + a2 * hi :=
  Int.le_trans h1 h2

theorem zero_shot_transfer_budget (n_src n_tgt n_tot : Int) (h : n_src + n_tgt = n_tot) :
    n_tot - n_src = n_tgt := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem graph_edge_count_doubled (m : Nat) :
    2 * m = m + m :=
  Nat.two_mul m

theorem multi_relation_agg_comm (z1 z2 : Int) :
    z1 + z2 = z2 + z1 :=
  Int.add_comm z1 z2

theorem discrepancy_gap_zero_iff (s : Int) :
    s - s = 0 :=
  Int.sub_self s

theorem domain_shift_invariant (s d : Int) :
    (s + d) - d = s :=
  Int.add_sub_cancel s d

end RailGadMultiplex
