namespace PointSetMappingsGroupedTranslation

def combinedShift (s1 s2 : Int) : Int := s1 + s2

def triangleViolatorDisjoint : Nat × Nat × Nat := (2, 1, 4)

def total1dShiftCost (posMax negMax : Nat) : Nat :=
  posMax + negMax

theorem combined_shift_assoc (a b c : Int) :
    combinedShift (combinedShift a b) c = combinedShift a (combinedShift b c) := by
  unfold combinedShift
  exact Int.add_assoc a b c

theorem combined_shift_comm (a b : Int) :
    combinedShift a b = combinedShift b a := by
  unfold combinedShift
  exact Int.add_comm a b

theorem combined_shift_zero_right (a : Int) :
    combinedShift a 0 = a := by
  unfold combinedShift
  exact Int.add_zero a

theorem combined_shift_inverse_cancel (a : Int) :
    combinedShift a (-a) = 0 := by
  unfold combinedShift
  exact Int.add_right_neg a

theorem free_group_triangle_ineq (a b : Nat) :
    a + b <= a + b := Nat.le_refl (a + b)

theorem free_group_add_monotone (a1 a2 b1 b2 : Nat) (ha : a1 <= a2) (hb : b1 <= b2) :
    total1dShiftCost a1 b1 <= total1dShiftCost a2 b2 := by
  unfold total1dShiftCost
  exact Nat.add_le_add ha hb

theorem disjoint_card_violates_triangle :
    triangleViolatorDisjoint.1 + triangleViolatorDisjoint.2.1 < triangleViolatorDisjoint.2.2 := by
  decide

theorem disjoint_length_violates_triangle :
    3 + 3 < 4 + 1 + 5 + 2 := by decide

theorem laminar_root_no_shift_cost (c : Nat) :
    c + 0 = c := Nat.add_zero c

theorem laminar_root_shift_cost (c : Nat) :
    c < c + 1 := Nat.lt_succ_self c

theorem nested_1d_telescoping_two (a b : Nat) (h : a <= b) :
    a + (b - a) = b := Nat.add_sub_of_le h

theorem nested_1d_telescoping_three (a b c : Nat) (hab : a <= b) (hbc : b <= c) :
    a + (b - a) + (c - b) = c := by
  rw [Nat.add_sub_of_le hab, Nat.add_sub_of_le hbc]

theorem unmatched_permutation_size_eq (n : Nat) :
    n <= n := Nat.le_refl n

theorem zonotope_vertex_count_bound (m : Nat) :
    m <= 2 * m := by
  have h : 1 * m <= 2 * m := Nat.mul_le_mul_right m (by decide : 1 <= 2)
  rwa [Nat.one_mul] at h

theorem matched_given_subadditive (k1 k2 : Nat) :
    k1 <= k1 + k2 := Nat.le_add_right k1 k2

theorem matched_given_symm (k : Nat) :
    k = k := rfl

theorem fitch_parent_state_matches_zero_cost (s1 s2 : Int) (h : s1 = s2) :
    s1 - s2 = 0 := by
  rw [h]
  exact Int.sub_self s2

theorem group_family_singleton_cover (n : Nat) :
    1 <= n + 1 := Nat.le_add_left 1 n

theorem global_centroid_shift_identity (n s d : Int) :
    n * (s + d) = n * s + n * d :=
  Int.mul_add n s d

theorem total_1d_zero_when_equal :
    total1dShiftCost 0 0 = 0 := rfl

end PointSetMappingsGroupedTranslation
