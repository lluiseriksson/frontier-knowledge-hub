namespace CayleyTreeActiveOrder

theorem parent_error_eroded_when_r_lt_k (k r : Int) (h : r < k) :
    0 < k + r * (-1) := by
  rw [Int.mul_neg, Int.mul_one, ← Int.sub_eq_add_neg]
  exact Int.sub_pos_of_lt h

theorem aligned_field_magnitude (k r : Int) :
    r * (-1) + k * (-1) = -(k + r) := by
  rw [Int.mul_neg, Int.mul_neg, Int.mul_one, Int.mul_one, Int.add_comm, Int.neg_add]

theorem aligned_positive_field (k r : Int) (hk : 0 < k) (hr : 0 < r) :
    0 < r + k :=
  Int.add_pos hr hk

theorem cayley_geometry_ratio_bound (k r : Nat) (h1 : 1 < r) (h2 : r < k) :
    1 < k :=
  Nat.lt_trans h1 h2

theorem stretched_exponent_power_monotone (r k : Nat) (hr : 1 < r) (hk : r < k) :
    r * r < k * k := by
  have hrpos : 0 < r := Nat.lt_trans (Nat.succ_pos 0) hr
  have hkpos : 0 < k := Nat.lt_trans hrpos hk
  have h1 : r * r < k * r := Nat.mul_lt_mul_of_pos_right hk hrpos
  have h2 : k * r < k * k := Nat.mul_lt_mul_of_pos_left hk hkpos
  exact Nat.lt_trans h1 h2

theorem tree_site_formula_k2_ng4 : (1 : Nat) + 3 * (8 - 1) = 22 := rfl

theorem tree_site_formula_k3_ng3 : (1 : Nat) + 4 * (3 - 1) = 9 := rfl

theorem layer_sum_recurrence (s k c : Nat) :
    (s + k * c) - k * c = s :=
  Nat.add_sub_cancel s (k * c)

theorem nonreciprocal_asymmetry_strict (r : Int) (h : 1 < r) :
    0 < r - 1 :=
  Int.sub_pos_of_lt h

theorem majority_vote_sign_preserve (m : Int) (hm : 0 < m) :
    0 < m * 1 := by
  rw [Int.mul_one]
  exact hm

theorem flip_noise_prob_complement (t : Int) :
    t + (1 - t) = 1 := by
  rw [Int.sub_eq_add_neg, Int.add_comm 1 (-t)]
  have har : t + (-t + 1) = (t + -t) + 1 := (Int.add_assoc t (-t) 1).symm
  have zt : t + -t = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, zt, Int.zero_add]

theorem noise_two_sides_sum : (1 : Nat) + 1 = 2 := rfl

theorem boundary_leaves_grow (k l : Nat) (hk : 1 <= k) (hl : 0 < l) :
    l <= k * l := by
  have h1 := Nat.mul_le_mul_right l hk
  rw [Nat.one_mul] at h1
  have _hl := hl
  exact h1

theorem generation_index_advance (g : Nat) :
    g < g + 1 :=
  Nat.lt_succ_self g

theorem spin_square_one_pos : (1 : Int) * 1 = 1 := rfl

theorem flipped_spin_neg_square : (-1 : Int) * (-1) = 1 := rfl

theorem magnetization_gap_pos (m1 m2 : Int) (h : m2 < m1) :
    0 < m1 - m2 :=
  Int.sub_pos_of_lt h

theorem timescale_separation_monotone (t1 t2 : Nat) (h : t1 <= t2) :
    t1 <= t2 + 1 :=
  Nat.le_trans h (Nat.le_succ t2)

theorem free_boundary_site_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem child_sum_comm (c1 c2 : Int) :
    c1 + c2 = c2 + c1 :=
  Int.add_comm c1 c2

end CayleyTreeActiveOrder
