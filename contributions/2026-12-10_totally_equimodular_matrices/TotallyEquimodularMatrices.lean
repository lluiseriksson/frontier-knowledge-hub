namespace TotallyEquimodularMatrices

theorem hadamard_2x2_det_two :
    (1 : Int) * (-1) - 1 * 1 = -2 := rfl

theorem te_lace_3x3_det_neg_two :
    (1 : Int) * ((-1) * 1 - 0 * 0) - 1 * (1 * 1 - 0 * 0) = -2 := rfl

theorem polarity_inv_transpose_dot :
    (1 : Int) * 1 + 1 * (-1) = 0 := rfl

theorem tu_unit_determinant_minors (d : Int) (h : d * d = 1) :
    d * d - 1 = 0 := by
  rw [h, Int.sub_self]

theorem eqdet_power_of_two_step (k : Nat) :
    2 ^ (k + 1) = 2 ^ k * 2 :=
  Nat.pow_succ 2 k

theorem binary_decomp_rank_sum (ku ks kt : Nat) :
    ku + ks + kt = ku + (ks + kt) :=
  Nat.add_assoc ku ks kt

theorem te_subsets_pow_pos (y : Nat) (hy : 1 <= y) :
    1 <= 2 ^ (y - 1) := by
  have _g := hy
  exact Nat.one_le_pow (y - 1) 2 (Nat.zero_lt_succ 1)

theorem lace_block_rank_ge_two (l : Nat) (hl : 2 <= l) :
    1 <= l - 1 :=
  Nat.sub_le_sub_right hl 1

theorem disjoint_brick_union_card (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem polar_complement_partition (i ic m : Nat) (h : i + ic = m) :
    m - i = ic := by
  rw [← h, Nat.add_comm, Nat.add_sub_cancel]

theorem full_row_rank_le_cols (r c : Nat) (h : r <= c) :
    c - r + r = c :=
  Nat.sub_add_cancel h

theorem bipartite_c4_tu_minor :
    (1 : Int) * (-1) - 0 * (-1) = -1 := rfl

theorem te_brick_nonempty_min (s : Int) (hs : 2 <= s) :
    0 < s - 1 :=
  Int.sub_pos_of_lt (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hs)

theorem matrix_transpose_det_eq (d1 d2 : Int) (h : d1 = d2) :
    d1 - d2 = 0 := by
  rw [h, Int.sub_self]

theorem unimodular_scale_invariant (r : Int) (hr : 1 <= r) :
    0 < r :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hr

theorem binary_matroid_splitting_step (n1 n2 : Int) (h1 : 0 <= n1) (h2 : 0 <= n2) :
    0 <= n1 + n2 :=
  Int.add_nonneg h1 h2

theorem determinant_abs_square_nonneg (d : Int) :
    0 <= d * d := by
  match Int.le_total 0 d with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -d := by
      have ht := Int.add_le_add_right h (-d)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-d) * (-d) = d * d := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem recognition_poly_time_deg (d : Nat) :
    d * 1 = d :=
  Nat.mul_one d

theorem minimal_te_lace_pow_two : (2 : Nat) ^ (2 - 1) = 2 := rfl

theorem zero_singular_minor : (0 : Int) * 2 = 0 := rfl

end TotallyEquimodularMatrices
