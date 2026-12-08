namespace ClosedWalkCriteriaGraphs

def edgeSlack (xu xv d : Int) : Int := (xv - xu) - d

def walk2Weight (d1 d2 : Int) : Int := d1 + d2

def walk3Weight (d1 d2 d3 : Int) : Int := d1 + d2 + d3

def revWeight (d : Int) : Int := -d

theorem lax_to_diff (xu xv d : Int) (h : xu + d ≤ xv) :
    d ≤ xv - xu := by
  have hs := Int.sub_le_sub_right h xu
  rw [Int.add_comm xu d, Int.add_sub_cancel] at hs
  exact hs

theorem diff_to_lax (xu xv d : Int) (h : d ≤ xv - xu) :
    xu + d ≤ xv := by
  have hs := Int.add_le_add_left h xu
  rw [@Int.sub_eq_add_neg xv xu, Int.add_comm xv (-xu), ← Int.add_assoc xu (-xu) xv] at hs
  rw [Int.add_right_neg xu, Int.zero_add] at hs
  exact hs

theorem rev_edge_leq_equiv (xu xv d : Int) (h : xv - xu ≤ d) :
    -d ≤ xu - xv := by
  have hs := Int.sub_le_sub_left h 0
  rw [Int.zero_sub, Int.zero_sub] at hs
  rw [@Int.sub_eq_add_neg xv xu, @Int.neg_add xv (-xu), Int.neg_neg xu] at hs
  rw [Int.add_comm (-xv) xu, ← @Int.sub_eq_add_neg xu xv] at hs
  exact hs

theorem eq_splits_bidir_slack (xu xv d : Int) (h : xv - xu = d) :
    edgeSlack xu xv d = 0 := by
  unfold edgeSlack
  rw [h, Int.sub_self]

theorem closed_walk2_obstruction (x0 x1 d01 d10 : Int)
    (h1 : x0 + d01 ≤ x1) (h2 : x1 + d10 ≤ x0) :
    walk2Weight d01 d10 ≤ 0 := by
  unfold walk2Weight
  have hsum := Int.add_le_add h1 h2
  have hL : (x0 + d01) + (x1 + d10) = (x0 + x1) + (d01 + d10) := by
    rw [Int.add_assoc x0 d01 (x1 + d10), ← Int.add_assoc d01 x1 d10, Int.add_comm d01 x1]
    rw [Int.add_assoc x1 d01 d10, ← Int.add_assoc x0 x1 (d01 + d10)]
  rw [hL, Int.add_comm x1 x0] at hsum
  have hs := Int.sub_le_sub_right hsum (x0 + x1)
  rw [Int.sub_self, Int.add_comm (x0 + x1) (d01 + d10), Int.add_sub_cancel] at hs
  exact hs

theorem closed_walk_zero_of_eq (d : Int) :
    walk2Weight d (revWeight d) = 0 := by
  unfold walk2Weight revWeight
  exact Int.add_right_neg d

theorem walk3_assoc (a b c : Int) :
    walk3Weight a b c = a + (b + c) := by
  unfold walk3Weight
  exact Int.add_assoc a b c

theorem positive_walk_sample_2_3_neg4 : walk3Weight 2 3 (-4) > 0 := by decide

theorem feasible_cycle_sum_nonpos : walk3Weight 1 2 (-4) ≤ 0 := by decide

theorem monotone_transport_order (a b lo hi : Int) (ha : 0 ≤ a) (hle : lo ≤ hi) :
    a * lo + b ≤ a * hi + b :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hle ha) b

theorem monotone_transport_mid_lo (a b lo mid : Int) (ha : 0 ≤ a) (hle : lo ≤ mid) :
    a * lo + b ≤ a * mid + b := monotone_transport_order a b lo mid ha hle

theorem monotone_transport_mid_hi (a b mid hi : Int) (ha : 0 ≤ a) (hle : mid ≤ hi) :
    a * mid + b ≤ a * hi + b := monotone_transport_order a b mid hi ha hle

theorem rev_involution (d : Int) : revWeight (revWeight d) = d := by
  unfold revWeight
  exact Int.neg_neg d

theorem potential_shift_invariant (x0 x1 c : Int) :
    (x1 + c) - (x0 + c) = x1 - x0 := by
  rw [@Int.sub_eq_add_neg (x1 + c) (x0 + c), @Int.neg_add x0 c]
  rw [Int.add_assoc x1 c (-x0 + -c), Int.add_comm c (-x0 + -c)]
  rw [Int.add_assoc (-x0) (-c) c, Int.add_left_neg c, Int.add_zero]
  rw [← @Int.sub_eq_add_neg x1 x0]

theorem slack_zero_symmetric (xu xv d : Int) (h : xv - xu = d) :
    xu - xv = -d := by
  rw [← h, @Int.sub_eq_add_neg xv xu, @Int.neg_add xv (-xu), Int.neg_neg xu]
  rw [Int.add_comm (-xv) xu, ← @Int.sub_eq_add_neg xu xv]

theorem walk3_shift_12 (a b c d : Int) :
    walk3Weight a b c + d = a + (b + (c + d)) := by
  unfold walk3Weight
  rw [Int.add_assoc a b c, Int.add_assoc a (b + c) d, Int.add_assoc b c d]

theorem shortest_path_triangle (du dv w : Int) (h : dv ≤ du + w) :
    dv - du ≤ w := by
  have hs := Int.sub_le_sub_right h du
  rw [Int.add_comm du w, Int.add_sub_cancel] at hs
  exact hs

theorem bidir_edge_count_double (m : Nat) : 2 * m = m + m := Nat.two_mul m

theorem infeasible_4node_cycle : walk3Weight 5 1 2 + (-6) > 0 := by decide

theorem feasible_zero_slack_0 : edgeSlack 0 0 0 = 0 := by rfl

end ClosedWalkCriteriaGraphs
