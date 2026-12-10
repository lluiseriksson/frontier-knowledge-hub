namespace InterrelatedActorImpacts

theorem impact_product_nonneg (r w : Int) (hr : 0 <= r) (hw : 0 <= w) :
    0 <= r * w :=
  Int.mul_nonneg hr hw

theorem total_impact_sum_three (i1 i2 i3 : Int)
    (_h1 : 0 <= i1) (h2 : 0 <= i2) (h3 : 0 <= i3) :
    i1 <= i1 + i2 + i3 :=
  Int.le_trans (Int.le_add_of_nonneg_right h2) (Int.le_add_of_nonneg_right h3)

theorem share_simplex_conservation (p1 p2 p3 : Int) (h : p1 + p2 + p3 = 1) :
    1 - (p1 + p2) = p3 := by
  rw [<- h, Int.add_comm (p1 + p2) p3, Int.add_sub_cancel]

theorem threshold_convex_balance (gm : Int) :
    2 * gm + (1 - gm) = 1 + gm := by
  rw [Int.two_mul, Int.sub_eq_add_neg]
  have g : gm + gm + (1 + -gm) = 1 + gm + (gm + -gm) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem mad_dispersion_nonneg (x med : Int) (h : med <= x) :
    0 <= x - med :=
  Int.sub_nonneg_of_le h

theorem actor_count_positive (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem layer_index_step (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem interrelation_symmetry (r w : Int) :
    r * w = w * r :=
  Int.mul_comm r w

theorem temporal_step_monotone (t1 t2 : Nat) (h : t1 <= t2) :
    t1 <= t2 + 1 :=
  Nat.le_trans h (Nat.le_succ t2)

theorem positive_median_denominator (m : Int) (hm : 0 < m) :
    0 <= m :=
  Int.le_of_lt hm

theorem impact_budget_partition (a b tot : Nat) (h : a + b = tot) :
    tot - a = b := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem dynamic_flow_nonneg (a b c : Int) (ha : 0 <= a) (hb : 0 <= b) (hc : 0 <= c) :
    0 <= a * b * c :=
  Int.mul_nonneg (Int.mul_nonneg ha hb) hc

theorem zero_relationship_zero_impact (w : Int) : 0 * w = 0 := Int.zero_mul w

theorem network_tie_weight_sum (w1 w2 : Int) :
    w1 + w2 = w2 + w1 :=
  Int.add_comm w1 w2

theorem multiactor_layer_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem dispersion_gap_zero_if_const (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem threshold_unit_bound (gm : Int) (h : gm <= 1) :
    0 <= 1 - gm :=
  Int.sub_nonneg_of_le h

theorem sample_odd_median_size (k : Nat) :
    0 < 2 * k + 1 :=
  Nat.zero_lt_succ (2 * k)

theorem cross_actor_influence_bound (i t : Int) (h : i <= t) :
    0 <= t - i :=
  Int.sub_nonneg_of_le h

theorem zero_initial_threshold : (1 : Int) + 0 = 1 := rfl

end InterrelatedActorImpacts
