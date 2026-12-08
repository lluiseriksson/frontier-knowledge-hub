namespace UniversalityRandomGraphsContainers

def degMaxEdges (d v : Nat) : Nat := d * v - d * (d + 1) / 2

def maxDegNum (delta : Nat) : Nat := delta + 2

def jkvNum (delta : Nat) : Nat := delta + 1

def starCoverEdges (n : Nat) : Nat := n - 1

theorem k_r_edge_identity (r : Int) :
    r * (r - 1) - 2 = (r + 1) * (r - 2) := by
  rw [Int.add_mul, Int.one_mul]
  have hr2 : r * (r - 2) = r * (r - 1) - r := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, ← Int.sub_sub r 1 1, Int.mul_sub r (r - 1) 1, Int.mul_one]
  rw [hr2]
  rw [@Int.sub_eq_add_neg (r * (r - 1)) r, @Int.sub_eq_add_neg r 2, @Int.sub_eq_add_neg (r * (r - 1)) 2]
  rw [Int.add_assoc (r * (r - 1)) (-r) (r + -2), ← Int.add_assoc (-r) r (-2)]
  rw [Int.add_left_neg r, Int.zero_add]

theorem maxdeg_threshold_pos (delta : Nat) : 0 < maxDegNum delta := by
  unfold maxDegNum
  exact Nat.add_pos_right delta (by decide : 0 < 2)

theorem jkv_lt_maxdeg (delta : Nat) : jkvNum delta < maxDegNum delta := by
  unfold jkvNum maxDegNum
  exact Nat.add_lt_add_left (by decide : 1 < 2) delta

theorem fn_gt_maxdeg_threshold (delta : Nat) :
    2 * delta - 1 < 2 * maxDegNum delta := by
  unfold maxDegNum
  rw [Nat.mul_add]
  have h1 : 2 * delta - 1 ≤ 2 * delta := Nat.sub_le (2 * delta) 1
  exact Nat.lt_of_le_of_lt h1 (Nat.lt_add_of_pos_right (by decide : 0 < 2 * 2))

theorem m2_tree_boundary_eq_1 (v : Nat) (_h : 3 ≤ v) :
    (v - 1 - 1) = v - 2 := by
  exact Nat.sub_sub v 1 1

theorem m2_two_degen_gap (v : Nat) (_h : 3 ≤ v) :
    (2 * v - 3) - 1 = 2 * (v - 2) := by
  rw [Nat.mul_sub, Nat.sub_sub, Nat.mul_comm 2 2]

theorem degen_edge_d1_e3 : degMaxEdges 1 3 = 2 := by rfl

theorem degen_edge_d2_e4 : degMaxEdges 2 4 = 5 := by rfl

theorem degen_edge_d3_e5 : degMaxEdges 3 5 = 9 := by rfl

theorem degen_m2_check_d3_v5 : (9 - 1 : Nat) ≤ 3 * (5 - 2) := by decide

theorem star_cover_lt_edges (n : Nat) (h : 4 ≤ n) :
    starCoverEdges n < n * (n - 1) / 2 := by
  unfold starCoverEdges
  have h1 : 1 ≤ n - 1 := Nat.le_sub_of_add_le (Nat.le_trans (by decide : 1 + 1 ≤ 4) h)
  have hlt : n - 1 < n := Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 4) h) (by decide : 0 < 1)
  have h2n : 2 * n ≤ n * (n - 1) := by
    have hn4 : 4 * (n - 1) ≤ n * (n - 1) := Nat.mul_le_mul_right (n - 1) h
    have h4eq : 4 * (n - 1) = 2 * (n - 1) + 2 * (n - 1) := by
      have h4 : (4 : Nat) = 2 + 2 := rfl
      rw [h4, Nat.add_mul]
    have h2n1 : 2 * n = 2 * (n - 1) + 2 := by
      have hn : n = (n - 1) + 1 := (Nat.sub_add_cancel (Nat.le_trans (by decide : 1 ≤ 4) h)).symm
      conv => lhs; rw [hn, Nat.mul_add, Nat.mul_one]
    have h2le : 2 ≤ 2 * (n - 1) := by
      have htmp := Nat.mul_le_mul_left 2 h1
      rw [Nat.mul_one] at htmp
      exact htmp
    rw [h2n1]
    exact Nat.le_trans (Nat.add_le_add_left h2le (2 * (n - 1))) (h4eq ▸ hn4)
  have hdiv := Nat.div_le_div_right h2n (c := 2)
  rw [Nat.mul_div_cancel_left n (by decide : 0 < 2)] at hdiv
  exact Nat.lt_of_lt_of_le hlt hdiv

theorem star_cover_n10_lt_45 : starCoverEdges 10 < 10 * 9 / 2 := by decide

theorem star_cover_n50_lt_1225 : starCoverEdges 50 < 50 * 49 / 2 := by decide

theorem lsz_prob_bound_check : (1 : Nat) * 64 ≤ 8 * 9 := by decide

theorem cc_delta_bound_check : (1 : Nat) < 2 := by decide

theorem complete_k4_m2_num : (6 : Nat) - 1 ≤ 5 := by decide

theorem complete_k5_m2_num : (10 : Nat) - 1 = 3 * 3 := by rfl

theorem m2_two_density_min_v : (3 : Nat) - 2 = 1 := by rfl

theorem container_two_round_deg : (1 : Nat) + 1 = 2 := by rfl

theorem exponent_gap_d2_num : (4 * 4 : Nat) = 16 := by rfl

end UniversalityRandomGraphsContainers
