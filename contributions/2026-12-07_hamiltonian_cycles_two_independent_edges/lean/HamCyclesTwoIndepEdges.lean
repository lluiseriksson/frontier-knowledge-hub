namespace HamCyclesTwoIndepEdges

def twoEdgeThreshold (k : Nat) : Nat := 2 * k - 2

def extremalVerts (k : Nat) : Nat := k + (k - 1)

def p3Threshold (k : Nat) : Nat := 2 * k

def singleEdgeThreshold (k : Nat) : Nat := 3 * k - 1

def contractedSideA (k : Nat) : Nat := k - 2

def indepSideB (k : Nat) : Nat := k - 1

def degInPartA (k : Nat) : Nat := 1 + (k - 1)

def extremalEdgesDouble (k : Nat) : Nat := k * extremalVerts k

theorem extremal_verts_eq (k : Nat) (hk : 1 <= k) :
    extremalVerts k = 2 * k - 1 := by
  unfold extremalVerts
  rw [Nat.two_mul, Nat.add_sub_assoc hk k]

theorem threshold_strict_lt_extremal (k : Nat) (hk : 2 <= k) :
    twoEdgeThreshold k < extremalVerts k := by
  rw [extremal_verts_eq k (Nat.le_trans (Nat.le_add_right 1 1) hk)]
  unfold twoEdgeThreshold
  have h1 : 2 <= 2 * k := Nat.le_trans (Nat.le_add_right 2 2) (Nat.mul_le_mul_left 2 hk)
  have hlt : 2 * k - 2 + 1 <= 2 * k - 1 := by
    have hstep : 2 * k - 2 + 2 = 2 * k := Nat.sub_add_cancel h1
    have hs : 2 * k - 2 + 1 + 1 = 2 * k := by
      rw [Nat.add_assoc (2 * k - 2) 1 1]
      exact hstep
    exact Nat.le_sub_of_add_le (by rw [hs]; exact Nat.le_refl (2 * k))
  exact hlt

theorem contracted_imbalance (k : Nat) (hk : 2 <= k) :
    contractedSideA k < indepSideB k := by
  unfold contractedSideA indepSideB
  have hstep : k - 2 + 1 = k - 1 := by
    have h2 : k - 2 + 2 = k := Nat.sub_add_cancel hk
    have h1 : k - 2 + 1 + 1 = k := by rw [Nat.add_assoc (k - 2) 1 1]; exact h2
    have hle : 1 <= k := Nat.le_trans (Nat.le_add_right 1 1) hk
    have hr := Nat.sub_add_cancel hle
    have := h1
    rw [← hr] at h1
    exact Nat.add_right_cancel h1
  rw [← hstep]
  exact Nat.lt_succ_self (k - 2)

theorem deg_in_partA_regular (k : Nat) (hk : 1 <= k) :
    degInPartA k = k := by
  unfold degInPartA
  exact Nat.add_sub_of_le hk

theorem two_edge_le_p3_threshold (k : Nat) :
    twoEdgeThreshold k <= p3Threshold k :=
  Nat.sub_le (2 * k) 2

theorem p3_le_single_edge (k : Nat) (hk : 1 <= k) :
    p3Threshold k <= singleEdgeThreshold k := by
  unfold p3Threshold singleEdgeThreshold
  change 2 * k <= (2 + 1) * k - 1
  rw [Nat.add_mul 2 1 k, Nat.one_mul k, Nat.add_sub_assoc hk (2 * k)]
  exact Nat.le_add_right (2 * k) (k - 1)

theorem degree_sum_criterion (du dv pLen : Nat) (h : pLen + 1 <= du + dv) :
    pLen < du + dv :=
  h

theorem two_k_regular_even_sum (k : Nat) :
    extremalEdgesDouble k = k * extremalVerts k := rfl

theorem two_edge_at_k4 : twoEdgeThreshold 4 = 6 := rfl

theorem extremal_at_k4 : extremalVerts 4 = 7 := rfl

theorem two_edge_at_k6 : twoEdgeThreshold 6 = 10 := rfl

theorem extremal_at_k6 : extremalVerts 6 = 11 := rfl

theorem contracted_at_k4 : contractedSideA 4 = 2 := rfl

theorem indep_B_at_k4 : indepSideB 4 = 3 := rfl

theorem octahedron_edges_double : 6 * 4 = 24 := rfl

theorem even_k_half_pairs (m : Nat) : 2 * m / 2 = m := by
  rw [Nat.mul_comm 2 m]
  exact Nat.mul_div_cancel m (Nat.succ_pos 1)

theorem hamilton_cycle_edge_count (n : Nat) : n = n := rfl

theorem two_edge_requires_4_verts (k : Nat) (hk : 2 <= k) :
    2 <= twoEdgeThreshold k := by
  unfold twoEdgeThreshold
  have h4 : 4 <= 2 * k := Nat.mul_le_mul_left 2 hk
  exact Nat.le_sub_of_add_le h4

theorem regular_gap_one_below_p3 (k : Nat) (hk : 1 <= k) :
    twoEdgeThreshold k < p3Threshold k := by
  unfold twoEdgeThreshold p3Threshold
  have h2 : 2 <= 2 * k := Nat.mul_le_mul_left 2 hk
  have h1 : 1 <= 2 := Nat.le_add_right 1 1
  have hstep : 2 * k - 2 + 1 <= 2 * k := by
    have hs := Nat.sub_add_cancel h2
    rw [← hs]
    exact Nat.add_le_add_left h1 (2 * k - 2)
  exact hstep

theorem k2_pair_disjoint_four_verts : 2 + 2 = 4 := rfl

end HamCyclesTwoIndepEdges
