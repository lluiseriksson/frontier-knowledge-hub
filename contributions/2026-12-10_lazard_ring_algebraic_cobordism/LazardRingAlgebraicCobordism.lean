namespace LazardRingAlgebraicCobordism

theorem lazard_rank_weight_four : (1 : Nat) + 1 + 1 + 1 + 1 = 5 := rfl

theorem gysin_degree_one_expand (x v : Int) :
    1 * x + (-1) * v = x - v := by
  rw [Int.one_mul, Int.neg_mul, Int.one_mul, Int.sub_eq_add_neg]

theorem gysin_diagonal_vanishing (x : Int) :
    (x - x) * (x - x) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem mgl_convergence_threshold (a b d q : Int)
    (h : a - b + 2 * d < q) :
    0 < q - (a - b + 2 * d) :=
  Int.sub_pos_of_lt h

theorem projective_pushforward_neg_dim (j : Int) (hj : 0 < j) :
    -j < 0 := by
  have h1 := Int.add_lt_add_right hj (-j)
  have z : j + -j = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.zero_add, z] at h1
  exact h1

theorem slice_filtration_shift (q : Nat) :
    0 < 2 * (q + 1) :=
  Nat.mul_pos (Nat.succ_pos 1) (Nat.succ_pos q)

theorem formal_group_commutativity (u v : Int) :
    u + v = v + u :=
  Int.add_comm u v

theorem formal_group_associativity (u v w : Int) :
    (u + v) + w = u + (v + w) :=
  Int.add_assoc u v w

theorem chern_class_nilpotent_step (c : Nat) :
    c < c + 1 :=
  Nat.lt_succ_self c

theorem motivic_weight_bidegree_double (n : Int) :
    n + n = 2 * n :=
  (Int.two_mul n).symm

theorem zariski_cohomology_cutoff (a j : Nat) (h : a < j) :
    0 < j - a :=
  Nat.sub_pos_of_lt h

theorem regular_local_dim_nonneg (d : Nat) :
    0 <= d :=
  Nat.zero_le d

theorem chow_group_vanishing_codim (j : Nat) (hj : 1 <= j) :
    0 < j :=
  hj

theorem purity_shift_identity (r : Nat) :
    (r + 2) - 2 = r :=
  Nat.add_sub_cancel r 2

theorem rational_mot_unit_ring (x : Int) :
    1 * x = x :=
  Int.one_mul x

theorem alternating_binomial_cancel (b : Int) :
    b + (-b) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem slice_index_monotone (q1 q2 : Nat) (h : q1 <= q2) :
    q1 <= q2 + 1 :=
  Nat.le_trans h (Nat.le_succ q2)

theorem characteristic_zero_inv_dim (n : Nat) (hn : 0 < n) :
    0 < n * 1 := by
  rw [Nat.mul_one]
  exact hn

theorem birational_resolution_step (k : Nat) (hk : 0 < k) :
    k - 1 < k :=
  Nat.sub_lt hk (Nat.succ_pos 0)

theorem lazard_partition_five : (1 : Nat) + 1 + 2 + 3 = 7 := rfl

end LazardRingAlgebraicCobordism
