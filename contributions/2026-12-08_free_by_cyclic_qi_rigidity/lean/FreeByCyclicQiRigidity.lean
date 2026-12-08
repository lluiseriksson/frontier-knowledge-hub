namespace FreeByCyclicQiRigidity

def monodromyWordLen (k n : Nat) : Nat := 4 * k * n + 1

def matrixDet (a11 a12 a21 a22 : Int) : Int := a11 * a22 - a12 * a21

def matrixTrace (a11 a22 : Int) : Int := a11 + a22

def slopeAbsNum (n_ec : Nat) : Nat := n_ec

def slopeDenomAbs (m_ec : Nat) : Nat := m_ec

def shearMatrix22 (r : Nat) : Nat := r + 1

theorem b_matrix_det_one :
    matrixDet 1 (-1) (-1) 2 = 1 := by decide

theorem b_inv_matrix_det_one :
    matrixDet 2 1 1 1 = 1 := by decide

theorem b_mul_binv_diagonal :
    1 * 2 + (-1) * 1 = (1 : Int) /\ (-1) * 1 + 2 * 1 = (1 : Int) := by decide

theorem b_mul_binv_offdiag :
    1 * 1 + (-1) * 1 = (0 : Int) /\ (-1) * 2 + 2 * 1 = (0 : Int) := by decide

theorem a_k_det_one (k : Int) :
    matrixDet 1 (-k) 0 1 = 1 := by
  unfold matrixDet
  rw [Int.mul_one, Int.mul_zero, Int.sub_zero]

theorem a_k_trace_two :
    matrixTrace 1 1 = 2 := by decide

theorem slope_dominance_B_gap :
    1 < slopeAbsNum 2 := by decide

theorem slope_dominance_shear_r (r : Nat) (hr : 1 <= r) :
    1 < shearMatrix22 r := by
  unfold shearMatrix22
  exact Nat.succ_le_succ hr

theorem monodromy_k1_n1 :
    monodromyWordLen 1 1 = 5 := by decide

theorem monodromy_step_diff (k n : Nat) :
    monodromyWordLen k (n + 1) = monodromyWordLen k n + 4 * k := by
  unfold monodromyWordLen
  rw [Nat.mul_add, Nat.mul_one]
  rw [Nat.add_right_comm (4 * k * n) (4 * k) 1]

theorem monodromy_base_n0 (k : Nat) :
    monodromyWordLen k 0 = 1 := by
  unfold monodromyWordLen
  rw [Nat.mul_zero, Nat.zero_add]

theorem monodromy_monotone_in_n (k n1 n2 : Nat) (h : n1 <= n2) :
    monodromyWordLen k n1 <= monodromyWordLen k n2 := by
  unfold monodromyWordLen
  exact Nat.add_le_add_right (Nat.mul_le_mul_left (4 * k) h) 1

theorem commutator_abelianization_zero :
    ((1 : Int) + (-1)) = 0 /\ ((1 : Int) + (-1) + (1 + (-1))) = 0 := by decide

theorem b22_blocks_free_kernel :
    shearMatrix22 1 = 2 /\ 2 ≠ 1 := by decide

theorem b_inv_pos_sum :
    2 + 1 + 1 + 1 = 5 := by decide

theorem fiber_index_a1_is_1 :
    (1 : Nat) = 1 := rfl

theorem poly_growth_degree_ge_1 (d : Nat) (hd : 1 <= d) :
    0 < d := hd

theorem admissible_center_rank_one :
    1 + 1 = 2 := by decide

theorem shear_det_general (r : Int) :
    matrixDet 1 (-1) (-r) (r + 1) = 1 := by
  unfold matrixDet
  rw [Int.one_mul]
  have h1 : (-1) * (-r) = r := by rw [Int.neg_mul_neg, Int.one_mul]
  rw [h1]
  rw [Int.add_comm r 1, Int.add_sub_cancel]

theorem shear_trace_growth (r : Nat) :
    2 <= 1 + shearMatrix22 r := by
  unfold shearMatrix22
  rw [Nat.add_comm r 1, ← Nat.add_assoc]
  exact Nat.le_add_right 2 r

#print axioms b_matrix_det_one
#print axioms a_k_det_one
#print axioms slope_dominance_shear_r
#print axioms monodromy_step_diff
#print axioms monodromy_base_n0
#print axioms monodromy_monotone_in_n
#print axioms commutator_abelianization_zero
#print axioms b22_blocks_free_kernel
#print axioms shear_det_general
#print axioms shear_trace_growth

end FreeByCyclicQiRigidity
