namespace HypergraphSetColorings

theorem binomial_half_bound_cleared (v w : Int) :
    2 * (v * (v - 1 - w)) - (v * (v - 1) - 2 * w) = (v - 1) * (v - 2 * w) := by
  rw [show (2 : Int) = 1 + 1 by rfl]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one, Int.neg_add]
  have g : v * v + v * v + (-v + -v) + (-(v * w) + -(v * w)) + (-(v * v) + v + (w + w)) =
      v * v + -v + (-(v * w) + w + (-(v * w) + w)) + ((v * v + -(v * v)) + (-v + v)) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem set_coloring_lower_one_cleared (v w : Int) :
    2 * ((v - 1) * (v - 1 - w)) - (v * (v - 1) - 2 * w) = (v - 2) * (v - 1 - 2 * w) := by
  have hL : 2 * ((v - 1) * (v - 1 - w)) - (v * (v - 1) - 2 * w) =
      2 * (v * (v - 1 - w)) - (v * (v - 1) - 2 * w) - 2 * (v - 1 - w) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.one_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.neg_add]
    ac_rfl
  rw [hL, binomial_half_bound_cleared]
  rw [show (2 : Int) = 1 + 1 by rfl]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.one_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.neg_add]
  ac_rfl

theorem uniform_rank_k_at_least_three (k : Nat) (hk : 3 <= k) :
    2 < k :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 2) hk

theorem palette_size_pos (s q d : Int) (h : d < s * q) :
    0 < s * q - d :=
  Int.sub_pos_of_lt h

theorem reduction_base_two_k (k h : Nat) :
    k * (h + 1) = k * h + k := by
  rw [Nat.mul_add, Nat.mul_one]

theorem symmetric_choose_even (b : Nat) :
    2 * b = b + b :=
  Nat.two_mul b

theorem triple_system_p_step (h : Nat) :
    3 * (h + 1) = 3 * h + 3 := by
  rw [Nat.mul_add, Nat.mul_one]

theorem turan_excess_nonneg (s n p : Int) (h : p <= s * n) :
    0 <= s * n - p :=
  Int.sub_nonneg_of_le h

theorem multiplicity_ceiling_le (w v : Int) (h : 2 * w <= v) :
    0 <= v - 2 * w :=
  Int.sub_nonneg_of_le h

theorem hypergraph_edge_monotone (m1 m2 : Nat) (h : m1 <= m2) :
    m1 <= m2 + 1 :=
  Nat.le_trans h (Nat.le_succ m2)

theorem finite_difference_step (n p : Int) (h : p <= n) :
    0 <= n - p :=
  Int.sub_nonneg_of_le h

theorem binomial_three_at_six : (6 : Nat) * 5 * 4 / 6 = 20 := rfl

theorem color_class_count_pos (s : Nat) (hs : 1 <= s) :
    0 < s :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hs

theorem reduction_h_pos (h d : Int) (hd : 1 <= d) (hh : h = d + 1) :
    2 <= h := by
  rw [hh]
  exact Int.add_le_add_right hd 1

theorem vertex_weight_balance (v1 v2 : Int) :
    v1 + v2 = v2 + v1 :=
  Int.add_comm v1 v2

theorem palette_discrepancy_zero (f1 f2 : Int) (h : f1 = f2) :
    f1 - f2 = 0 := by
  rw [h, Int.sub_self]

theorem asymptotic_exponent_pos (t : Nat) : 0 < t + 1 := Nat.zero_lt_succ t

theorem forbidden_subgraph_slack (e f : Int) (h : f <= e) :
    0 <= e - f :=
  Int.sub_nonneg_of_le h

theorem set_coloring_sum_comm (a b c : Int) :
    a + (b + c) = c + (a + b) := by
  ac_rfl

theorem uniform_hyperedge_cardinality (k : Nat) (hk : 3 <= k) :
    1 <= k :=
  Nat.le_trans (Nat.le_succ 1) (Nat.le_trans (Nat.le_succ 2) hk)

end HypergraphSetColorings
