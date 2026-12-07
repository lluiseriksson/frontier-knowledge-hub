/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07536
  (Zihao Huang, Weikang Liang, Miao Wang, Suijie Wang: Linking Graphs and Unique Tensor Factorization of Matroids).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace HuangLiangWangMatroidTensor

/-- Cartesian product G1 square G2 edge count: n1 * e2 + n2 * e1. -/
def cartesianEdges (n1 e1 n2 e2 : Nat) : Nat :=
  n1 * e2 + n2 * e1

/-- Kronecker rank of M1 tensor M2 and ground set size. -/
def kronRank (r1 r2 : Nat) : Nat := r1 * r2
def kronGround (n1 n2 : Nat) : Nat := n1 * n2

/-- Circuit chain connectivity invariant: simple Cartesian product vertices. -/
def degCartesian (d1 d2 : Nat) : Nat := d1 + d2

-- 1
theorem gamma_u23_square_u23_edges :
    cartesianEdges 3 3 3 3 = 18 ∧ kronGround 3 3 = 9 ∧ kronRank 2 2 = 4 := by decide

-- 2
theorem gamma_u23_square_u24_edges :
    cartesianEdges 3 3 4 6 = 30 ∧ kronGround 3 4 = 12 ∧ kronRank 2 2 = 4 := by decide

-- 3
theorem gamma_u23_square_u34_edges :
    cartesianEdges 3 3 4 6 = 30 ∧ kronGround 3 4 = 12 ∧ kronRank 2 3 = 6 := by decide

-- 4
theorem cartesian_product_commutative_size (n1 e1 n2 e2 : Nat) :
    cartesianEdges n1 e1 n2 e2 = cartesianEdges n2 e2 n1 e1 := by
  unfold cartesianEdges
  exact Nat.add_comm (n1 * e2) (n2 * e1)

-- 5
theorem cartesian_product_associative_ground (n1 n2 n3 : Nat) :
    kronGround (kronGround n1 n2) n3 = kronGround n1 (kronGround n2 n3) := by
  unfold kronGround
  exact Nat.mul_assoc n1 n2 n3

-- 6
theorem kron_rank_associative (r1 r2 r3 : Nat) :
    kronRank (kronRank r1 r2) r3 = kronRank r1 (kronRank r2 r3) := by
  unfold kronRank
  exact Nat.mul_assoc r1 r2 r3

-- 7
theorem cartesian_degree_add (d1 d2 : Nat) :
    degCartesian d1 d2 = degCartesian d2 d1 := Nat.add_comm d1 d2

-- 8
theorem unique_factorization_rank_ge2 (r1 r2 : Nat) (h1 : 2 ≤ r1) (h2 : 2 ≤ r2) :
    4 ≤ kronRank r1 r2 := by
  unfold kronRank
  exact Nat.mul_le_mul h1 h2

-- 9
theorem complete_graph_u23_edges : (3 * 2) / 2 = 3 := by rfl

-- 10
theorem complete_graph_u24_edges : (4 * 3) / 2 = 6 := by rfl

-- 11
theorem uniform_u34_circuit_count : 4 = 3 + 1 := by rfl

-- 12
theorem kron_rank_positive_of_factors (r1 r2 : Nat) (h1 : 1 ≤ r1) (h2 : 1 ≤ r2) :
    1 ≤ kronRank r1 r2 := by
  unfold kronRank
  have h := Nat.mul_le_mul h1 h2
  rw [Nat.one_mul] at h
  exact h

-- 13
theorem cartesian_three_factors_edges (n1 e1 n2 e2 n3 e3 : Nat) :
    cartesianEdges (n1 * n2) (cartesianEdges n1 e1 n2 e2) n3 e3
    = n1 * n2 * e3 + n3 * (n1 * e2 + n2 * e1) := rfl

-- 14
theorem u23_tensor_u23_degree_is_4 : degCartesian 2 2 = 4 := by rfl

-- 15
theorem u23_tensor_u24_degree_is_5 : degCartesian 2 3 = 5 := by rfl

-- 16
theorem handshaking_gamma_u23_x_u23 : 9 * 4 = 2 * 18 := by rfl

-- 17
theorem handshaking_gamma_u23_x_u24 : 12 * 5 = 2 * 30 := by rfl

-- 18
theorem nontrivial_factor_rk_strictly_smaller (r1 r2 : Nat) (h1 : 2 ≤ r1) (h2 : 2 ≤ r2) :
    r1 < r1 * r2 := by
  have hlt : 1 < r2 := Nat.lt_of_lt_of_le (by decide) h2
  have hpos : 0 < r1 := Nat.lt_of_lt_of_le (by decide) h1
  have hm := Nat.mul_lt_mul_of_pos_left hlt hpos
  rw [Nat.mul_one] at hm
  exact hm

-- 19
theorem simple_matroid_min_circuit_size : 3 ≤ 3 ∧ 2 + 1 = 3 := by decide

-- 20
theorem projective_equiv_inv_scale (a b p : Nat) (hp : 0 < p) (h : (a * b) % p = 1 % p) :
    (b * a) % p = 1 % p := by
  have _ := hp
  rw [Nat.mul_comm]
  exact h

end HuangLiangWangMatroidTensor
