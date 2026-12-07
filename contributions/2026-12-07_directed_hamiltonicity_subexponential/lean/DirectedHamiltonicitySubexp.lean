namespace DirectedHamiltonicitySubexp

def sparseOutdegBound (q : Nat) : Nat := 36 * q * q

def sparseMaxDegFromS (s : Nat) : Nat := 36 * (s + 2) ^ 4

def cnfWidthC4 (epsInv : Nat) : Nat := 2 * (6 * epsInv)

def cnfWidthGeneral (cPlus2 epsInv : Nat) : Nat := 2 * (cPlus2 * epsInv)

def hubVertexCount (n : Nat) : Nat := n + 1

def isolationTrialCount (k : Nat) : Nat := 2 ^ (1 + k)

def minUndirectedVertices : Nat := 3

def survivalNumerator (p n : Nat) : Nat := (p - 1) ^ n

def survivalDenominator (p n : Nat) : Nat := p ^ n

theorem sparse_outdeg_monotone (q1 q2 : Nat) (h : q1 <= q2) :
    sparseOutdegBound q1 <= sparseOutdegBound q2 := by
  unfold sparseOutdegBound
  have hsq : q1 * q1 <= q2 * q2 := Nat.mul_le_mul h h
  rw [Nat.mul_assoc 36 q1 q1, Nat.mul_assoc 36 q2 q2]
  exact Nat.mul_le_mul_left 36 hsq

theorem sparse_outdeg_s_cap (q s : Nat) (h : q <= (s + 2) ^ 2) :
    sparseOutdegBound q <= sparseMaxDegFromS s := by
  unfold sparseMaxDegFromS
  have h1 : sparseOutdegBound q <= sparseOutdegBound ((s + 2) ^ 2) :=
    sparse_outdeg_monotone q ((s + 2) ^ 2) h
  have hpow : (s + 2) ^ 2 * (s + 2) ^ 2 = (s + 2) ^ 4 := by
    rw [← Nat.pow_add (s + 2) 2 2]
  have hEq : sparseOutdegBound ((s + 2) ^ 2) = 36 * (s + 2) ^ 4 := by
    unfold sparseOutdegBound
    rw [Nat.mul_assoc 36 ((s + 2) ^ 2) ((s + 2) ^ 2), hpow]
  rw [← hEq]
  exact h1

theorem sparse_outdeg_zero : sparseOutdegBound 0 = 0 := rfl

theorem sparse_outdeg_one : sparseOutdegBound 1 = 36 := rfl

theorem sparse_outdeg_two : sparseOutdegBound 2 = 144 := rfl

theorem cnf_width_c4_unit : cnfWidthC4 1 = 12 := rfl

theorem cnf_width_c4_half : cnfWidthC4 2 = 24 := rfl

theorem cnf_width_even (cPlus2 epsInv : Nat) :
    cnfWidthGeneral cPlus2 epsInv = 2 * (cPlus2 * epsInv) := rfl

theorem cnf_width_monotone (k e1 e2 : Nat) (h : e1 <= e2) :
    cnfWidthGeneral k e1 <= cnfWidthGeneral k e2 := by
  unfold cnfWidthGeneral
  exact Nat.mul_le_mul_left 2 (Nat.mul_le_mul_left k h)

theorem hub_adds_one_vertex (n : Nat) :
    hubVertexCount n = n + 1 := rfl

theorem hub_gt_n (n : Nat) : n < hubVertexCount n :=
  Nat.lt_succ_self n

theorem undirected_guard_ge_3 (n : Nat) (h : minUndirectedVertices <= n) :
    3 <= n := h

theorem two_lt_undirected_guard : 2 < minUndirectedVertices :=
  Nat.lt_succ_self 2

theorem isolation_trials_ge_two (k : Nat) :
    2 <= isolationTrialCount k := by
  unfold isolationTrialCount
  rw [Nat.pow_add 2 1 k, Nat.pow_one]
  exact Nat.le_mul_of_pos_right 2 (Nat.pow_pos (Nat.succ_pos 1))

theorem isolation_trials_even (k : Nat) :
    isolationTrialCount k = 2 * 2 ^ k := by
  unfold isolationTrialCount
  rw [Nat.pow_add 2 1 k, Nat.pow_one]

theorem survival_num_pos (p n : Nat) (hp : 2 <= p) :
    1 <= survivalNumerator p n := by
  unfold survivalNumerator
  have h1 : 1 <= p - 1 := by
    have hp1 : 1 + 1 <= p := hp
    exact Nat.le_sub_of_add_le hp1
  exact Nat.pow_pos h1

theorem survival_num_le_den (p n : Nat) :
    survivalNumerator p n <= survivalDenominator p n := by
  unfold survivalNumerator survivalDenominator
  exact Nat.pow_le_pow_left (Nat.sub_le p 1) n

theorem survival_p7_n4_num : survivalNumerator 7 4 = 1296 := rfl

theorem survival_p7_n4_den : survivalDenominator 7 4 = 2401 := rfl

theorem sparse_outdeg_s0 : sparseMaxDegFromS 0 = 576 := rfl

end DirectedHamiltonicitySubexp
