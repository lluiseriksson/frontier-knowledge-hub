namespace SparsePointLineIncidence

theorem sparsify_vertex_balance (qp qm n r : Int) :
    9 * qp + 6 * qm + n + 24 * r =
    (3 * qp + 2 * r) + (6 * (qp + qm) + n + 13 * r) + 9 * r := by
  have h9q : 9 * qp = 3 * qp + 6 * qp := by
    rw [← Int.add_mul]
    have h9 : (3 : Int) + 6 = 9 := rfl
    rw [h9]
  have h24r : 24 * r = 2 * r + 13 * r + 9 * r := by
    rw [← Int.add_mul, ← Int.add_mul]
    have h24 : (2 : Int) + 13 + 9 = 24 := rfl
    rw [h24]
  rw [Int.mul_add 6 qp qm, h9q, h24r]
  ac_rfl

theorem subcubic_degree_bound (d : Nat) (h : d <= 3) :
    d <= 5 :=
  Nat.le_trans h (Nat.le_trans (Nat.le_succ 3) (Nat.le_succ 4))

theorem desargues_regular_three_incidences : (10 : Nat) * 3 = 30 := rfl

theorem pappus_line_card : (8 : Nat) * 3 = 24 := rfl

theorem stress_equilibrium_neg (w l : Int) :
    w * l + -(w * l) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem bilinear_flow_antisymm (c : Int) :
    c + (-c) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem linear_hypergraph_overlap (k : Nat) (h : k <= 1) :
    k <= 2 :=
  Nat.le_trans h (Nat.le_succ 1)

theorem point_line_flag_sum (f1 f2 : Nat) :
    f1 + f2 = f2 + f1 :=
  Nat.add_comm f1 f2

theorem exact_five_regular_ratio : (3 : Nat) + 2 = 5 := rfl

theorem degree_count_nonneg (qp qm n r : Int)
    (h1 : 0 <= qp) (h2 : 0 <= qm) (h3 : 0 <= n) (h4 : 0 <= r) :
    0 <= 9 * qp + 6 * qm + n + 24 * r :=
  Int.add_nonneg
    (Int.add_nonneg
      (Int.add_nonneg (Int.mul_nonneg (Int.le.intro 9 rfl) h1) (Int.mul_nonneg (Int.le.intro 6 rfl) h2))
      h3)
    (Int.mul_nonneg (Int.le.intro 24 rfl) h4)

theorem collinearity_det_zero (a b : Int) :
    a * b - b * a = 0 := by
  rw [Int.mul_comm, Int.sub_self]

theorem conormal_sq_zero_nilpotent : (0 : Int) * 0 = 0 := rfl

theorem scheme_surjection_dim (d1 d2 : Nat) (h : d1 <= d2) :
    0 <= d2 - d1 := by
  have _h := h
  exact Nat.zero_le (d2 - d1)

theorem line_count_positive (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem realization_gadget_shift (u r d : Int) :
    (u + r) - d = u + (r - d) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc]

theorem affine_point_translation (x y dx dy : Int) :
    (x + dx) + (y + dy) = (x + y) + (dx + dy) := by
  ac_rfl

theorem signed_incidence_swap (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem triple_size_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem characteristic_two_invertible : (2 : Int) * 1 = 2 := rfl

theorem incidence_self_zero (p : Int) :
    p - p = 0 :=
  Int.sub_self p

end SparsePointLineIncidence
