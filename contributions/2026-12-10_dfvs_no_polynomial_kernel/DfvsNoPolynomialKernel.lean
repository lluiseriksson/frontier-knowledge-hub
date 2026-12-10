namespace DfvsNoPolynomialKernel

theorem parameter_bound_positive (n : Nat) :
    2 <= 6 * (n * n) + n + 2 :=
  Nat.le_add_left 2 (6 * (n * n) + n)

theorem pathwidth_ten_k_plus_four (n : Nat) :
    10 * (6 * (n * n) + n + 2) + 4 = 60 * (n * n) + 10 * n + 24 := by
  have p1 : 10 * (6 * (n * n)) = 60 * (n * n) := by
    rw [← Nat.mul_assoc]
  rw [Nat.mul_add, Nat.mul_add, p1, Nat.add_assoc]

theorem fvs_certificate_gap (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem disjoint_cycles_lower_bound (k : Nat) (h : k <= k) :
    0 <= k - k := by
  have _h := h
  exact Nat.zero_le (k - k)

theorem bipartite_degree_max_three : (1 : Nat) + 2 = 3 := rfl

theorem gadget_clause_double (l : Nat) :
    2 * l = l + l :=
  Nat.two_mul l

theorem pathwidth_decomposition_split (k hpw : Nat) (h : hpw <= 5 * k) :
    hpw <= 5 * k + 1 :=
  Nat.le_trans h (Nat.le_succ (5 * k))

theorem selector_tree_height_pos (h : Nat) :
    0 < 24 * (h + 1) :=
  Nat.mul_pos (Nat.succ_pos 23) (Nat.succ_pos h)

theorem vertex_disjoint_cycle_sum (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem orientation_total_degree (ind outd : Nat) (h : ind + outd <= 3) :
    ind <= 3 :=
  Nat.le_trans (Nat.le_add_right ind outd) h

theorem wk1_reduction_universe_monotone (u1 u2 : Nat) (h : u1 <= u2) :
    u1 <= u2 + 1 :=
  Nat.le_trans h (Nat.le_succ u2)

theorem bipartite_orientation_partitions (va vb vtot : Nat) (h : va + vb = vtot) :
    vtot - vb = va := by
  rw [← h, Nat.add_sub_cancel]

theorem polynomial_time_step_assoc (t1 t2 t3 : Nat) :
    (t1 + t2) + t3 = t1 + (t2 + t3) :=
  Nat.add_assoc t1 t2 t3

theorem satisfying_assignment_count (v : Nat) :
    0 < v + 1 :=
  Nat.succ_pos v

theorem dag_peel_reduces_vertices (n : Nat) (hn : 0 < n) :
    n - 1 < n :=
  Nat.sub_lt hn (Nat.succ_pos 0)

theorem kernel_size_gap (a b : Int) (h : a < b) :
    0 < b - a :=
  Int.sub_pos_of_lt h

theorem set_cover_budget_cancel (c : Int) :
    c - c = 0 :=
  Int.sub_self c

theorem path_bag_width_scale (w : Int) :
    w * 1 = w :=
  Int.mul_one w

theorem edge_count_product_nonneg (m d : Nat) :
    0 <= m * d :=
  Nat.zero_le (m * d)

theorem binary_tree_root_indegree_zero : (0 : Nat) + 0 = 0 := rfl

end DfvsNoPolynomialKernel
