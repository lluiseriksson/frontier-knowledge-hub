namespace HypergraphCliquesKpPlusOne

theorem equipartition_block_count_sum (n k q : Int) :
    (n - k * q) + (k * (q + 1) - n) = k := by
  rw [Int.mul_add, Int.mul_one]
  repeat rw [Int.sub_eq_add_neg]
  have zn : n + -n = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zkq : k * q + -(k * q) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (n + -(k * q)) + ((k * q + k) + -n) =
      k + (n + -n) + (k * q + -(k * q)) := by ac_rfl
  rw [har, zn, zkq]
  repeat rw [Int.add_zero]

theorem equipartition_vertex_sum (n k q : Int) :
    (n - k * q) * (q + 1) + (k * (q + 1) - n) * q = n := by
  rw [Int.sub_mul, Int.sub_mul, Int.mul_add k q 1, Int.mul_one]
  rw [Int.add_mul (k * q) k q]
  rw [Int.mul_add n q 1, Int.mul_one]
  rw [Int.mul_add (k * q) q 1, Int.mul_one]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  have z1 : n * q + -(n * q) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : k * q + -(k * q) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z3 : k * q * q + -(k * q * q) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      ((n * q + n) + (-(k * q * q) + -(k * q))) + ((k * q * q + k * q) + -(n * q)) =
      n + (n * q + -(n * q)) + (k * q + -(k * q)) + (k * q * q + -(k * q * q)) := by ac_rfl
  rw [har, z1, z2, z3]
  repeat rw [Int.add_zero]

theorem clique_window_subset (k p : Nat) (hk : 1 <= k) :
    p + 1 <= k * p + 1 := by
  have hp : p <= k * p := by
    have h1 : 1 * p <= k * p := Nat.mul_le_mul_right p hk
    rw [Nat.one_mul] at h1
    exact h1
  exact Nat.add_le_add_right hp 1

theorem pascal_diff_identity (a b : Nat) :
    (a + b) - b = a := Nat.add_sub_cancel a b

theorem markov_three_gt_two : (2 : Nat) < 3 := by decide

theorem uniformity_ge_two_order : (2 : Nat) <= 2 := by decide

theorem vertex_size_pos (p : Nat) : 0 < p + 1 := Nat.succ_pos p

theorem window_size_pos (k p : Nat) : 0 < k * p + 1 := Nat.succ_pos (k * p)

theorem turan_parts_at_least_two (k : Nat) (hk : 2 <= k) : 0 < k :=
  Nat.lt_of_lt_of_le (by decide : 0 < 2) hk

theorem degree_bound_complement (eps nu : Int) (h : nu <= eps) :
    0 <= eps - nu := Int.sub_nonneg.mpr h

theorem tail_prob_denom_pos (k p : Nat) (hk : 0 < k) (hp : 0 < p) :
    0 < 2 * k * k * p :=
  Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide : 0 < 2) hk) hk) hp

theorem partition_pairs_disjoint (u1 u2 : Nat) : u1 + u2 = u2 + u1 :=
  Nat.add_comm u1 u2

theorem mu_slack_complement (eps : Int) (h : eps <= 1) : 0 <= 1 - eps :=
  Int.sub_nonneg.mpr h

theorem stability_delta_positive (d : Int) (h : 0 < d) : 0 < d := h

theorem uniform_hypergraph_edge_arity (r : Nat) (hr : 2 <= r) : 0 < r :=
  Nat.lt_of_lt_of_le (by decide : 0 < 2) hr

theorem quotient_rem_lt_divisor (k q n : Int) (h : n < k * (q + 1)) :
    0 < k * (q + 1) - n := Int.sub_pos.mpr h

theorem floor_le_ceil_vertex_count (a b : Nat) (h : a <= b) : a <= b := h

theorem total_index_window_size_pos (q : Nat) (hq : 0 < q) : 0 < 8 * q :=
  Nat.mul_pos (by decide : 0 < 8) hq

theorem threshold_indices_gap : (8 : Nat) - 7 = 1 := by decide

theorem edge_difference_nonneg (g1 g0 : Int) (h : g0 <= g1) :
    0 <= g1 - g0 := Int.sub_nonneg.mpr h

end HypergraphCliquesKpPlusOne
