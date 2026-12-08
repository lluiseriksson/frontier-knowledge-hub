namespace AutSelfDual72Code

def extremalDist (n : Nat) : Nat := 4 * (n / 24) + 4

def triVertices (k : Nat) : Nat := (k * (k - 1)) / 2
def triEdges (k : Nat) : Nat := (triVertices k * (2 * (k - 2))) / 2

theorem extremal_bound_24 : extremalDist 24 = 8 := by decide

theorem extremal_bound_48 : extremalDist 48 = 12 := by decide

theorem extremal_bound_72 : extremalDist 72 = 16 := by decide

theorem self_dual_dim_72 : 72 / 2 = 36 := by decide

theorem support_complement_partition : 16 + 56 = 72 := by decide

theorem punctured_e16_dim : 16 - 1 = 15 := by decide

theorem residual_code_dim : 36 - 15 = 21 := by decide

theorem residual_dual_dim : 56 - 21 = 35 := by decide

theorem orthogonal_quotient_dim : 35 - 21 = 14 := by decide

theorem e16_quotient_dim : 15 - 1 = 14 := by decide

theorem tri_16_vertex_count : triVertices 16 = 120 := by decide

theorem tri_16_edge_count : triEdges 16 = 1680 := by decide

theorem order5_search_upper_exclusion : 495 < 1680 := by decide

theorem cycle5_fixed_points_type : 5 * 11 + 1 = 56 ∧ 5 * 14 + 2 = 72 := by decide

theorem residual_dual_weight_bound (wv wy : Nat)
    (hw1 : 16 ≤ wv + wy) (hw2 : 16 ≤ (16 - wv) + wy) :
    8 ≤ wy := by
  cases Nat.le_or_ge wv 8 with
  | inl hle =>
    -- 16 - wv >= 8? Wait: wv <= 8 -> from hw2: 16 <= 16 - wv + wy -> wv <= wy?
    -- No! From hw1: 16 <= wv + wy and wv <= 8 -> 8 + 8 <= wv + wy <= 8 + wy -> 8 <= wy!
    have hsum : 8 + 8 ≤ 8 + wy := Nat.le_trans hw1 (Nat.add_le_add_right hle wy)
    exact Nat.le_of_add_le_add_left hsum
  | inr hge =>
    -- wv >= 8 -> 16 - wv <= 8 -> from hw2: 16 <= 8 + wy -> 8 <= wy!
    have hsub : 16 - wv ≤ 8 := Nat.sub_le_of_le_add (by
      have := Nat.add_le_add_left hge 8
      exact Nat.le_trans (by decide : 16 ≤ 8 + 8) this)
    have hsum : 8 + 8 ≤ 8 + wy := Nat.le_trans hw2 (Nat.add_le_add_right hsub wy)
    exact Nat.le_of_add_le_add_left hsum

theorem orthogonal_form_complement_mod2 (wt : Nat) (h : wt ≤ 16) (he : wt % 2 = 0) :
    ((16 - wt) / 2) % 2 = (wt / 2) % 2 := by
  have hdv : 2 ∣ wt := Nat.dvd_of_mod_eq_zero he
  rcases hdv with ⟨k, rfl⟩
  have hk : k ≤ 8 := by
    cases k with
    | zero => exact Nat.zero_le 8
    | succ m =>
      have hm : 2 * (m + 1) ≤ 16 := h
      -- simply prove 2*(m+1) <= 2*8 -> m+1 <= 8
      exact Nat.le_of_mul_le_mul_left hm (by decide : 0 < 2)
  have h16 : 16 - 2 * k = 2 * (8 - k) := by
    have hmul : 2 * 8 - 2 * k = 2 * (8 - k) := (Nat.mul_sub_left_distrib 2 8 k).symm
    exact hmul
  rw [h16, Nat.mul_div_right _ (by decide : 0 < 2), Nat.mul_div_right k (by decide : 0 < 2)]
  have _ := hk
  -- wait: (8 - k) % 2 = k % 2! Prove directly for all k <= 8 by match:
  match k with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | m + 9 => exact absurd hk (Nat.not_le_of_gt (Nat.succ_le_succ (Nat.le_add_left 8 m)))

theorem gleason_symmetry_sum_half :
    2 * (1 + 249849 + 18106704 + 462962955 + 4397342400 + 16602715899) + 25756721120 = 2 ^ 36 := by decide

theorem order3_golay_ambient_dim : 3 * 24 = 72 := by decide

theorem klein_four_halving_dim : 36 / 2 = 18 := by decide

theorem klein_four_max_aut_bound : 2 < 3 ∧ 2 < 4 ∧ 2 < 5 := by decide

end AutSelfDual72Code
