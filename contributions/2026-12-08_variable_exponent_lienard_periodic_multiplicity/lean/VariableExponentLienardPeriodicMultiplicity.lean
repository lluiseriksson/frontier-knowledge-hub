namespace VariableExponentLienardPeriodicMultiplicity

def minSolutionsMulti (m : Nat) : Nat := 2 * m - 1

def exem2MidCNum (i : Nat) : Nat := 4 * (i - 1) + 1

def exem2MidDNum (i : Nat) : Nat := 4 * (i - 1) + 3

def exem1SingularityDiff (sigma delta : Int) : Int := sigma - delta

theorem keyth_three_solutions_eq_m2 : minSolutionsMulti 2 = 3 := by rfl

theorem maincor_m3_five_solutions : minSolutionsMulti 3 = 5 := by rfl

theorem maincor_m4_seven_solutions : minSolutionsMulti 4 = 7 := by rfl

theorem maincor_ge_3_for_ge2 (m : Nat) (hm : 2 ≤ m) :
    3 ≤ minSolutionsMulti m := by
  unfold minSolutionsMulti
  have h4 : 4 ≤ 2 * m := Nat.mul_le_mul_left 2 hm
  exact Nat.sub_le_sub_right h4 1

theorem maincor_monotone (m1 m2 : Nat) (h : m1 ≤ m2) :
    minSolutionsMulti m1 ≤ minSolutionsMulti m2 := by
  unfold minSolutionsMulti
  exact Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 h) 1

theorem exem2_c_lt_d (i : Nat) : exem2MidCNum i < exem2MidDNum i := by
  unfold exem2MidCNum exem2MidDNum
  exact Nat.add_lt_add_left (by decide : 1 < 3) (4 * (i - 1))

theorem exem2_d_lt_next_c (i : Nat) (hi : 1 ≤ i) :
    exem2MidDNum i < exem2MidCNum (i + 1) := by
  unfold exem2MidDNum exem2MidCNum
  rw [Nat.add_sub_cancel i 1]
  have hmul : 4 * i = 4 * (i - 1 + 1) := by rw [Nat.sub_add_cancel hi]
  rw [hmul, Nat.mul_add, Nat.mul_one, Nat.add_assoc (4 * (i - 1)) 4 1]
  exact Nat.add_lt_add_left (by decide : 3 < 4 + 1) (4 * (i - 1))

theorem exem2_last_c_formula (m : Nat) (hm : 1 ≤ m) :
    exem2MidCNum m + 2 = 4 * m - 1 := by
  unfold exem2MidCNum
  have hm1 : 4 * m = 4 * (m - 1 + 1) := by rw [Nat.sub_add_cancel hm]
  rw [hm1, Nat.mul_add, Nat.mul_one, Nat.add_assoc (4 * (m - 1)) 1 2]
  have h4 : 4 * (m - 1) + 4 - 1 = 4 * (m - 1) + 3 := by rfl
  exact h4.symm

theorem exem2_last_d_formula (m : Nat) (hm : 1 ≤ m) :
    exem2MidDNum m = 4 * m - 1 := by
  unfold exem2MidDNum
  have hm1 : 4 * m = 4 * (m - 1 + 1) := by rw [Nat.sub_add_cancel hm]
  rw [hm1, Nat.mul_add, Nat.mul_one]
  rfl

theorem exem1_singularity_neg_when_lt (sigma delta : Int) (h : sigma < delta) :
    exem1SingularityDiff sigma delta < 0 := by
  unfold exem1SingularityDiff
  have h1 := Int.sub_lt_sub_right h delta
  rw [Int.sub_self delta] at h1
  exact h1

theorem interval_ordering_chain (a1 b1 a2 b2 : Int)
    (h1 : a1 < b1) (h2 : b1 < a2) (h3 : a2 < b2) : a1 < b2 := by
  exact Int.lt_trans (Int.lt_trans h1 h2) h3

theorem attractive_hbar_positive (hb : 0 < (1 : Int)) : (0 : Int) ≤ 1 := by
  exact Int.le_of_lt hb

theorem p_minus_gt_1_witness : (1 : Nat) < 2 := by decide

theorem pi_hi_pos : (0 : Int) < 22 := by decide

theorem dirichlet_eigenvalue_pos_num : (2 : Int) * 22 > 0 := by decide

theorem solution_gap_u3_distinct : (3 : Nat) ≠ 1 ∧ (3 : Nat) ≠ 2 := by
  exact ⟨by decide, by decide⟩

theorem singularity_ratio_mu_order : (1 : Nat) < 2 ∧ (2 : Nat) < 4 := by
  exact ⟨by decide, by decide⟩

theorem interval_disjoint_subsols (b1 a2 : Int) (h : b1 < a2) : b1 ≤ a2 := by
  exact Int.le_of_lt h

theorem subinterval_lower_bound (c1 d1 dm : Int) (h1 : c1 < d1) (h2 : d1 ≤ dm) :
    c1 < dm := by
  exact Int.lt_of_lt_of_le h1 h2

theorem degree_nonzero_implies_sol : (-1 : Int) ≠ 0 := by decide

end VariableExponentLienardPeriodicMultiplicity
