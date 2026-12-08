namespace GenusTwoSurfaceSubgroupsPsln

def surfEuler (g b : Int) : Int := 2 - 2 * g - b

def flipSignPow (n : Nat) : Int := if n % 2 = 0 then 1 else -1

def anosovSubscript (n : Nat) : Nat := if n % 2 = 1 then 1 else 2

theorem chi_torus_one_hole : surfEuler 1 1 = -1 := by rfl

theorem chi_genus_two_closed : surfEuler 2 0 = -2 := by rfl

theorem double_torus_gluing_euler :
    surfEuler 1 1 + surfEuler 1 1 = surfEuler 2 0 := by rfl

theorem frenet_sum_dim_identity (i n : Nat) (h : i < n) :
    i + (n - 1 - i) + 1 = n := by
  have hi : i ≤ n - 1 := Nat.le_pred_of_lt h
  rw [Nat.add_sub_cancel' hi]
  exact Nat.sub_add_cancel (Nat.le_trans (by decide : 1 ≤ 1) (Nat.zero_lt_of_lt h))

theorem anosov_n4_is_p2 : anosovSubscript 4 = 2 := by rfl

theorem anosov_n5_is_p1 : anosovSubscript 5 = 1 := by rfl

theorem anosov_n6_is_p2 : anosovSubscript 6 = 2 := by rfl

theorem anosov_n7_is_p1 : anosovSubscript 7 = 1 := by rfl

theorem anosov_subscript_in_bounds (n : Nat) :
    1 ≤ anosovSubscript n ∧ anosovSubscript n ≤ 2 := by
  unfold anosovSubscript
  split
  · exact ⟨Nat.le_refl 1, by decide⟩
  · exact ⟨by decide, Nat.le_refl 2⟩

theorem j_square_sign_n4 : flipSignPow 3 = -1 := by rfl

theorem j_square_sign_n5 : flipSignPow 4 = 1 := by rfl

theorem j_involution_fourth_power (n : Nat) :
    flipSignPow n * flipSignPow n = 1 := by
  unfold flipSignPow
  split
  · exact Int.one_mul 1
  · rfl

theorem psln_min_rank_ge4 (n : Nat) (h : 4 ≤ n) : 3 < n := h

theorem torus_fund_group_gen_count : (2 : Nat) + 2 = 4 := by rfl

theorem upper_shear_det_one : (1 : Int) * 1 = 1 := by rfl

theorem minor_2x2_positive_ex : (2 : Int) * 3 - 1 * 1 = 5 := by rfl

theorem minor_2x2_nonneg_pos (a b c d : Int) (h : b * c < a * d) :
    0 < a * d - b * c := by
  exact Int.sub_pos.mpr h

theorem twist_formula_conjugation_id (a : Int) : a - a = 0 := by
  exact Int.sub_self a

theorem flip_index_sum (i n : Nat) (h : i ≤ n - 1) :
    i + (n - 1 - i) = n - 1 := by
  exact Nat.add_sub_cancel' h

theorem flag_subspace_chain_monotone (d1 d2 n : Nat) (h1 : d1 ≤ d2) (h2 : d2 ≤ n) :
    d1 ≤ n := by
  exact Nat.le_trans h1 h2

end GenusTwoSurfaceSubgroupsPsln
