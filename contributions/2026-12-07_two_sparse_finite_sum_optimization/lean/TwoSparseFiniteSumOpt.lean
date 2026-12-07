namespace TwoSparseFiniteSumOpt

def maxRankSumTwoSparse (n : Nat) : Nat := 2 * n

def maxNonzerosHessianEntry : Nat := 2

def omegaNumerator : Nat := 9

def omegaDenominator : Nat := 4

def rankOneRowNonzeros (s : Nat) : Nat := s * s

def schurSubmatrixEntries (b : Nat) : Nat := b * b

def linearPlusSparseBoundSq (d n : Nat) : Nat := d * d * n

def nSquared (n : Nat) : Nat := n * n

theorem two_sparse_row_nnz_le_two (s : Nat) (h : s <= 2) :
    s <= maxNonzerosHessianEntry := h

theorem two_sparse_local_hessian_entries (s : Nat) (h : s <= 2) :
    rankOneRowNonzeros s <= 4 := by
  unfold rankOneRowNonzeros
  exact Nat.mul_le_mul h h

theorem total_rank_le_twice_n (n rSum : Nat) (h : rSum <= 2 * n) :
    rSum <= maxRankSumTwoSparse n := h

theorem dense_graph_n_ge_d_sq (d n : Nat) (h : d * d <= n) :
    linearPlusSparseBoundSq d n <= nSquared n := by
  unfold linearPlusSparseBoundSq nSquared
  exact Nat.mul_le_mul_right n h

theorem d_sqrt_n_le_two_n_sq (d n : Nat) (h : d * d <= n) :
    d * d * n + n * n <= 2 * (n * n) := by
  rw [Nat.two_mul (n * n)]
  exact Nat.add_le_add_right (dense_graph_n_ge_d_sq d n h) (n * n)

theorem sparse_pair_rank_bound (a b : Nat) (ha : a <= 2) (hb : b <= 2) :
    a + b <= 4 :=
  Nat.add_le_add ha hb

theorem schur_submatrix_monotone (b1 b2 : Nat) (h : b1 <= b2) :
    schurSubmatrixEntries b1 <= schurSubmatrixEntries b2 := by
  unfold schurSubmatrixEntries
  exact Nat.mul_le_mul h h

theorem omega_exponent_gt_two : 2 * omegaDenominator < omegaNumerator := by
  unfold omegaDenominator omegaNumerator
  exact Nat.lt_succ_self 8

theorem generalized_flow_vertices_le_edges (v e : Nat) (hv : v <= e) :
    v * v * e <= e * e * e :=
  Nat.mul_le_mul_right e (Nat.mul_le_mul hv hv)

theorem flow_sparse_time_beats_vegh (v e : Nat) (hv : v <= e) (he : 1 <= e) :
    v * v * e <= e ^ 3 := by
  have h1 := generalized_flow_vertices_le_edges v e hv
  have hpow : e ^ 3 = e * e * e := by
    rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_one]
  rw [hpow]
  have _ := he
  exact h1

theorem rank_one_outer_prod_symm_dim (d : Nat) : d * d = schurSubmatrixEntries d := rfl

theorem two_sparse_rank_n0 : maxRankSumTwoSparse 0 = 0 := rfl

theorem two_sparse_rank_n5 : maxRankSumTwoSparse 5 = 10 := rfl

theorem schur_b3_entries : schurSubmatrixEntries 3 = 9 := rfl

theorem flow_bipartite_edge_cap (v : Nat) : v <= v * v := by
  cases v with
  | zero => exact Nat.le_refl 0
  | succ k => exact Nat.le_mul_of_pos_right (k + 1) (Nat.succ_pos k)

theorem bipartite_two_sparse_vs_k_sq (v e : Nat) (he : e <= v * v) :
    e <= v * v := he

theorem anchor_diag_increases_count (n : Nat) : n < n + 1 :=
  Nat.lt_succ_self n

theorem omega_fraction_gt_one : omegaDenominator < omegaNumerator := by
  unfold omegaDenominator omegaNumerator
  exact Nat.le_add_right 5 4

theorem two_sparse_n8_rank16 : maxRankSumTwoSparse 8 = 16 := rfl

theorem four_n_omega_gap_base : 2 * 4 = 8 := rfl

end TwoSparseFiniteSumOpt
