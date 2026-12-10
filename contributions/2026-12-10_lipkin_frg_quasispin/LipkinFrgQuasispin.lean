namespace LipkinFrgQuasispin

theorem lipkin_jx_jy_equivalence (jp jm : Int) :
    (jp + jm) * (jp + jm) - (jp - jm) * (jp - jm) = 4 * (jp * jm) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have e1 : jm * jp = jp * jm := Int.mul_comm jm jp
  rw [e1]
  simp only [Int.neg_add, Int.neg_neg]
  have h4 : 4 * (jp * jm) = (jp * jm + jp * jm) + (jp * jm + jp * jm) := by
    rw [show (4 : Int) = 1 + 1 + 1 + 1 by rfl]
    simp only [Int.add_mul, Int.one_mul]
    ac_rfl
  rw [h4]
  have g : jp * jp + jp * jm + (jp * jm + jm * jm) + (-(jp * jp) + jp * jm + (jp * jm + -(jm * jm))) =
      jp * jm + jp * jm + (jp * jm + jp * jm) + ((jp * jp + -(jp * jp)) + (jm * jm + -(jm * jm))) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem lipkin_sum_sq_equivalence (jp jm : Int) :
    (jp + jm) * (jp + jm) + (jp - jm) * (jp - jm) = 2 * (jp * jp) + 2 * (jm * jm) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have e1 : jm * jp = jp * jm := Int.mul_comm jm jp
  rw [e1, Int.two_mul (jp * jp), Int.two_mul (jm * jm)]
  have g : jp * jp + jp * jm + (jp * jm + jm * jm) + (jp * jp + -(jp * jm) + (-(jp * jm) + jm * jm)) =
      jp * jp + jp * jp + (jm * jm + jm * jm) + ((jp * jm + -(jp * jm)) + (jp * jm + -(jp * jm))) := by ac_rfl
  rw [g]
  simp only [Int.add_right_neg, Int.add_zero]

theorem casimir_spin_one_diag : (1 : Int) * 1 + (2 + 0) / 2 = 2 := rfl

theorem casimir_spin_one_mid : (0 : Int) * 0 + (2 + 2) / 2 = 2 := rfl

theorem su2_trace_vanishes (e : Int) :
    e + 0 + (-e) = 0 := by
  rw [Int.add_zero, Int.add_right_neg]

theorem lipkin_even_sector_det_nonpos (e v : Int) (he : 0 <= e * e) (hv : 0 <= v * v) :
    -(e * e + v * v) <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.add_nonneg he hv)

theorem phase_boundary_critical_coupling (v n eps : Int) (h : eps <= v * n) :
    0 <= v * n - eps :=
  Int.sub_nonneg_of_le h

theorem pauli_anticommutator_one : (1 : Int) + 0 = 1 := rfl

theorem fermion_number_conservation (np nm ntot : Nat) (h : np + nm = ntot) :
    ntot - np = nm := by
  rw [<- h, Nat.add_comm, Nat.add_sub_cancel]

theorem normal_phase_gap_pos (eps vn : Int) (h : vn < eps) :
    0 < eps - vn :=
  Int.sub_pos_of_lt h

theorem spin_representation_dim (j_twice : Nat) :
    0 < j_twice + 1 :=
  Nat.zero_lt_succ j_twice

theorem density_matrix_pos_semidef (n : Int) (hn : 0 <= n) (h1 : n <= 1) :
    0 <= n * (1 - n) :=
  Int.mul_nonneg hn (Int.sub_nonneg_of_le h1)

theorem frg_flow_telescoping (e0 e1 e2 : Int) :
    (e1 - e0) + (e2 - e1) = e2 - e0 := by
  simp only [Int.sub_eq_add_neg]
  have g : e1 + -e0 + (e2 + -e1) = e2 + -e0 + (e1 + -e1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem ladder_op_step_balance (m : Int) :
    (m + 1) - (m - 1) = 2 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have g : m + 1 + (-m + 1) = 1 + 1 + (m + -m) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]
  rfl

theorem parity_symmetry_inv (x : Int) :
    (-x) * (-x) = x * x := by
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem thermodynamic_limit_scale (n m : Nat) (h : n <= m) :
    2 * n <= 2 * m :=
  Nat.mul_le_mul_left 2 h

theorem energy_shift_symm (e1 e2 : Int) :
    e1 + e2 = e2 + e1 :=
  Int.add_comm e1 e2

theorem casimir_j_plus_one_pos (j : Nat) :
    0 <= j * (j + 1) :=
  Nat.zero_le (j * (j + 1))

theorem hartree_fock_coupling_ratio (v n : Int) :
    v * (n - 1) + v = v * n := by
  rw [Int.mul_sub, Int.mul_one, Int.sub_add_cancel]

theorem ground_state_symm_break_bound (g0 gc : Int) (h : g0 <= gc) :
    0 <= gc - g0 :=
  Int.sub_nonneg_of_le h

end LipkinFrgQuasispin
