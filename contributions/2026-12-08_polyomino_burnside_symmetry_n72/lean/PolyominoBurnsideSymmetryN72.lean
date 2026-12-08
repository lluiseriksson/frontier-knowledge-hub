namespace PolyominoBurnsideSymmetryN72

def mirrorSum (m90 m90v m45 : Nat) : Nat := m90 + m90v + m45

def rot180Sum (rc rm rv : Nat) : Nat := rc + 2 * rm + rv

theorem burnside_free_onesided_diff (fix m r180 r90 : Nat) :
    (fix + 2 * m + r180 + 2 * r90) = (fix + r180 + 2 * r90) + 2 * m := by
  rw [Nat.add_assoc fix (2 * m) r180, Nat.add_comm (2 * m) r180]
  rw [← Nat.add_assoc fix r180 (2 * m)]
  rw [Nat.add_assoc (fix + r180) (2 * m) (2 * r90), Nat.add_comm (2 * m) (2 * r90)]
  rw [← Nat.add_assoc (fix + r180) (2 * r90) (2 * m)]

theorem burnside_mirror_extraction (free one m fix r180 r90 : Nat)
    (hfree : 8 * free = fix + 2 * m + r180 + 2 * r90)
    (hone : 4 * one = fix + r180 + 2 * r90) :
    2 * m = 8 * free - 4 * one := by
  rw [hfree, hone, burnside_free_onesided_diff, Nat.add_comm (fix + r180 + 2 * r90) (2 * m)]
  exact (Nat.add_sub_cancel (2 * m) (fix + r180 + 2 * r90)).symm

theorem free_le_fixed (fix m r180 r90 free : Nat)
    (hm : m ≤ fix) (hr1 : r180 ≤ fix) (hr9 : r90 ≤ fix)
    (hfree : 8 * free = fix + 2 * m + r180 + 2 * r90) :
    free ≤ fix := by
  have h1 : fix + 2 * m + r180 + 2 * r90 ≤ fix + 2 * fix + fix + 2 * fix := by
    have a1 : fix + 2 * m ≤ fix + 2 * fix := Nat.add_le_add_left (Nat.mul_le_mul_left 2 hm) fix
    have a2 : fix + 2 * m + r180 ≤ fix + 2 * fix + fix := Nat.add_le_add a1 hr1
    exact Nat.add_le_add a2 (Nat.mul_le_mul_left 2 hr9)
  have h68 : fix + 2 * fix + fix + 2 * fix ≤ 8 * fix := by
    have h6 : fix + 2 * fix + fix + 2 * fix = 6 * fix := by
      have : fix + 2 * fix = 3 * fix := by
        calc
          fix + 2 * fix = 1 * fix + 2 * fix := by rw [Nat.one_mul]
          _ = (1 + 2) * fix := (Nat.add_mul 1 2 fix).symm
      rw [this]
      calc
        3 * fix + fix + 2 * fix = 3 * fix + 1 * fix + 2 * fix := by rw [Nat.one_mul]
        _ = (3 + 1) * fix + 2 * fix := by rw [← Nat.add_mul 3 1 fix]
        _ = (4 + 2) * fix := (Nat.add_mul 4 2 fix).symm
    rw [h6]
    exact Nat.mul_le_mul_right fix (by decide : 6 ≤ 8)
  rw [← hfree] at h1
  have h8 : 8 * free ≤ 8 * fix := Nat.le_trans h1 h68
  exact Nat.le_of_mul_le_mul_left h8 (by decide : 0 < 8)

theorem fixed_le_eight_free (fix m r180 r90 free : Nat)
    (hfree : 8 * free = fix + 2 * m + r180 + 2 * r90) :
    fix ≤ 8 * free := by
  rw [hfree]
  have h1 : fix ≤ fix + 2 * m := Nat.le_add_right _ _
  have h2 : fix + 2 * m ≤ fix + 2 * m + r180 := Nat.le_add_right _ _
  have h3 : fix + 2 * m + r180 ≤ fix + 2 * m + r180 + 2 * r90 := Nat.le_add_right _ _
  exact Nat.le_trans h1 (Nat.le_trans h2 h3)

theorem odd_n_no_edge_rot180 (rm rv : Nat) (h1 : rm = 0) (h2 : rv = 0) (rc : Nat) :
    rot180Sum rc rm rv = rc := by
  unfold rot180Sum; rw [h1, h2, Nat.mul_zero, Nat.add_zero]

theorem odd_n_mirror_m90v_zero (m90 m45 : Nat) :
    mirrorSum m90 0 m45 = m90 + m45 := by
  unfold mirrorSum; rw [Nat.add_zero]

theorem small_n3_burnside_free : (6 + 2 * 4 + 2 + 2 * 0) / 8 = 2 := by decide

theorem small_n3_burnside_onesided : (6 + 2 + 2 * 0) / 4 = 2 := by decide

theorem small_n4_burnside_bounds :
    19 ≤ 8 * 5 ∧ 5 ≤ 19 ∧ 19 ≤ 4 * 7 ∧ 7 ≤ 19 := by decide

theorem polyomino_small_counts_match : (1 : Nat) + 2 + 6 + 19 + 63 = 91 := by decide

theorem d4_group_order_eight : 2 * 4 = 8 := by decide

theorem c4_rotation_subgroup_order : (4 : Nat) * 2 = 8 := by decide

theorem m90v_even_symmetry_pair (k : Nat) : k + k = 2 * k := (Nat.two_mul k).symm

theorem mirror_diff_sum_m90_m45 (m90 m45 m : Nat) (h : m = m90 + m45) :
    m - m90 = m45 := by
  rw [h, Nat.add_comm m90 m45, Nat.add_sub_cancel]

theorem klarner_ratio_lower_step (f1 f2 : Nat) (h : 4 * f1 < f2) :
    3 * f1 < f2 := by
  have h34 : 3 * f1 ≤ 4 * f1 := Nat.mul_le_mul_right f1 (by decide : 3 ≤ 4)
  exact Nat.lt_of_le_of_lt h34 h

theorem klarner_ratio_upper_step (f1 f2 : Nat) (h : f2 * 1000 < 4065 * f1) :
    f2 * 1000 < 4100 * f1 := by
  have h1 : 4065 * f1 ≤ 4100 * f1 := Nat.mul_le_mul_right f1 (by decide : 4065 ≤ 4100)
  exact Nat.lt_of_lt_of_le h h1

theorem onesided_burnside_div4 (n : Nat) :
    (4 * n) % 4 = 0 := by
  rw [Nat.mul_mod_right]

theorem free_burnside_div8 (n : Nat) :
    (8 * n) % 8 = 0 := by
  rw [Nat.mul_mod_right]

theorem free_to_onesided_ratio_two (f : Nat) : f ≤ 2 * f := by
  rw [Nat.two_mul]; exact Nat.le_add_right f f

theorem mirror_types_count : 3 + 3 + 2 = 8 := by decide

end PolyominoBurnsideSymmetryN72
