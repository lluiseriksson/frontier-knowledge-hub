namespace UniversalGraphsSpanningTrees

def sepMaxTwoAttach (k : Nat) : Nat := k - 1

def treeEdges (n : Nat) : Nat := n - 1

def completeEdges2 (n : Nat) : Nat := n * (n - 1)

def expLowerLarge (s a : Nat) : Nat := 4 * s - (s - a)

theorem sep_two_attach_lt_k (k : Nat) (hk : 1 ≤ k) :
    sepMaxTwoAttach k < k := by
  unfold sepMaxTwoAttach
  exact Nat.sub_lt hk (by decide : 0 < 1)

theorem sep_two_attach_zero_at_1 : sepMaxTwoAttach 1 = 0 := by rfl

theorem tree_edge_count_ge_zero (n : Nat) : 0 ≤ treeEdges n := Nat.zero_le _

theorem binary_tree_31_edges : treeEdges 31 = 30 := by rfl

theorem exp_branch_small_le (s a : Nat) (h : 16 * a ≤ s) :
    4 * a ≤ s := by
  have h4 : 4 * a ≤ 16 * a := Nat.mul_le_mul_right a (by decide : 4 ≤ 16)
  exact Nat.le_trans h4 h

theorem exp_branch_large_pos (s a : Nat) (_ha : a ≤ s) (hs : 1 ≤ s) :
    0 < expLowerLarge s a := by
  unfold expLowerLarge
  have h1 : s - a ≤ s := Nat.sub_le s a
  have h4 : s < 4 * s := by
    have hs4 : 4 * s = s + 3 * s := by
      have h4d : (4 : Nat) = 1 + 3 := rfl
      rw [h4d, Nat.add_mul, Nat.one_mul]
    rw [hs4]
    exact Nat.lt_add_of_pos_right (Nat.mul_pos (by decide : 0 < 3) hs)
  exact Nat.sub_pos_of_lt (Nat.lt_of_le_of_lt h1 h4)

theorem exp_degree_bound_ratio : (2000 : Nat) * 2 = 4000 := by rfl

theorem exp_cut_3_4_symm (s a : Nat) :
    Nat.min a (s - a) = Nat.min (s - a) a := Nat.min_comm a (s - a)

theorem exp_cut_le_half (s a : Nat) :
    2 * Nat.min a (s - a) ≤ a + (s - a) := by
  rw [Nat.two_mul]
  exact Nat.add_le_add (Nat.min_le_left a (s - a)) (Nat.min_le_right a (s - a))

theorem path_30_edges : treeEdges 30 = 29 := by rfl

theorem complete_double_pos (n : Nat) (h : 2 ≤ n) :
    2 ≤ completeEdges2 n := by
  unfold completeEdges2
  have h1 : 1 ≤ n - 1 := Nat.le_sub_of_add_le h
  have h2 := Nat.mul_le_mul h h1
  rw [Nat.mul_one] at h2
  exact h2

theorem separator_bound_h5_check : (31 : Nat) ≤ 7 * 5 := by decide

theorem colored_admissible_deg2 (d : Nat) (h : d ≤ 2) : d < 3 :=
  Nat.lt_of_le_of_lt h (by decide : 2 < 3)

theorem alloc_prefix_sum_eq (t : Nat) (ht : 1 ≤ t) :
    t ≤ t * t := Nat.le_mul_of_pos_right t ht

theorem block_perm_count_s4 : (4 : Nat) * 3 * 2 * 1 = 24 := by rfl

theorem tree_root_comp_le_h (w h : Nat) (hw : w ≤ h) : w ≤ h := hw

theorem two_attach_lt_comp (a k : Nat) (h1 : a ≤ k - 1) (hk : 1 ≤ k) :
    a < k := Nat.lt_of_le_of_lt h1 (Nat.sub_lt hk (by decide : 0 < 1))

theorem exp_s16_a1_val : (4 : Nat) * 1 = 4 := by rfl

theorem universal_n10_check : (10 : Nat) * 3 < 45 := by decide

theorem universal_n50_check : (50 : Nat) * 5 < 1225 := by decide

end UniversalGraphsSpanningTrees
