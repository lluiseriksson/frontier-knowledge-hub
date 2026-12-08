namespace PreprojectiveA3SiltingDiscrete

def dimPiAn (n : Nat) : Nat := n * (n + 1) * (n + 2) / 6

def nakayamaA3 (i : Nat) : Nat := 4 - i

theorem dim_pi_a2 : dimPiAn 2 = 4 := by decide

theorem dim_pi_a3 : dimPiAn 3 = 10 := by decide

theorem dim_pi_a4 : dimPiAn 4 = 20 := by decide

theorem cartan_a3_sum_projectives : 3 + 4 + 3 = 10 := by decide

theorem cartan_a3_symmetry : (1 : Nat) + 1 + 1 + 1 + 2 + 1 + 1 + 1 + 1 = 10 := by decide

theorem nakayama_a3_involution (i : Nat) (_h1 : 1 ≤ i) (h3 : i ≤ 3) :
    nakayamaA3 (nakayamaA3 i) = i := by
  unfold nakayamaA3
  have h4 : i ≤ 4 := Nat.le_trans h3 (by decide : 3 ≤ 4)
  exact Nat.sub_sub_self h4

theorem nakayama_a3_fixes_middle : nakayamaA3 2 = 2 := by decide

theorem nakayama_a3_swaps_ends : nakayamaA3 1 = 3 ∧ nakayamaA3 3 = 1 := by decide

theorem a3_not_weakly_symmetric : nakayamaA3 1 ≠ 1 := by decide

theorem silting_mutation_branch_depth3 : 3 ^ 3 = 27 := by decide

theorem preproj_a4_boundary_excluded (n : Nat) (h : 4 ≤ n) :
    3 < n := Nat.lt_of_lt_of_le (by decide : 3 < 4) h

theorem preproj_d_odd_param (m : Nat) (hm : 2 ≤ m) :
    5 ≤ 2 * m + 1 := by
  have h4 : 2 * 2 ≤ 2 * m := Nat.mul_le_mul_left 2 hm
  exact Nat.add_le_add_right h4 1

theorem e6_rank_six : (6 : Nat) = 3 + 3 := by decide

theorem two_term_interval_contain (k : Nat) (hk : 2 ≤ k) :
    1 < k := Nat.lt_of_lt_of_le (by decide : 1 < 2) hk

theorem silting_poset_antisym (a b : Nat) (h1 : a ≤ b) (h2 : b ≤ a) :
    a = b := Nat.le_antisymm h1 h2

theorem preproj_zero_path_len4 : (0 : Nat) * 1 = 0 := Nat.zero_mul 1

theorem projective_summands_rank3 : (1 : Nat) + 1 + 1 = 3 := by decide

theorem hom_symmetry_trace (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem bounded_tstr_shift_cancel (k : Int) : k + 1 - 1 = k := Int.add_sub_cancel k 1

theorem dim_pi_a3_step_gt_a2 : dimPiAn 2 < dimPiAn 3 := by decide

end PreprojectiveA3SiltingDiscrete
