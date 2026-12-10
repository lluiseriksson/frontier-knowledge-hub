namespace SquareTermMatrix

theorem det_two_by_two_swap_rows (a b c d : Int) :
    c * b - d * a = -(a * d - b * c) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem det_identity_two_by_two : (1 : Int) * 1 - 0 * 0 = 1 := rfl

theorem affine_shift_preserves_diff (a11 a12 c1 x1 y1 x2 y2 : Int) :
    (a11 * x1 + a12 * y1 + c1) - (a11 * x2 + a12 * y2 + c1) =
    a11 * (x1 - x2) + a12 * (y1 - y2) := by
  have hL : (a11 * x1 + a12 * y1 + c1) - (a11 * x2 + a12 * y2 + c1) =
      (a11 * x1 + -(a11 * x2)) + (a12 * y1 + -(a12 * y2)) + (c1 + -c1) := by
    simp only [Int.sub_eq_add_neg]
    simp only [Int.neg_add]
    ac_rfl
  have hR : a11 * (x1 - x2) + a12 * (y1 - y2) =
      (a11 * x1 + -(a11 * x2)) + (a12 * y1 + -(a12 * y2)) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  rw [hL, hR, Int.add_right_neg, Int.add_zero]

theorem cramer_x_elimination (a11 a12 a21 a22 dx dy : Int) :
    a22 * (a11 * dx + a12 * dy) - a12 * (a21 * dx + a22 * dy) =
    (a11 * a22 - a12 * a21) * dx := by
  have hL : a22 * (a11 * dx + a12 * dy) - a12 * (a21 * dx + a22 * dy) =
      (a11 * a22 * dx + -(a12 * a21 * dx)) + (a22 * a12 * dy + -(a12 * a22 * dy)) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add]
    simp only [Int.neg_add]
    ac_rfl
  have hR : (a11 * a22 - a12 * a21) * dx =
      a11 * a22 * dx + -(a12 * a21 * dx) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.neg_mul]
  have h0 : a22 * a12 * dy + -(a12 * a22 * dy) = 0 := by
    have hs : a22 * a12 * dy = a12 * a22 * dy := by ac_rfl
    rw [hs, Int.add_right_neg]
  rw [hL, h0, Int.add_zero, hR]

theorem cramer_y_elimination (a11 a12 a21 a22 dx dy : Int) :
    a11 * (a21 * dx + a22 * dy) - a21 * (a11 * dx + a12 * dy) =
    (a11 * a22 - a12 * a21) * dy := by
  have hL : a11 * (a21 * dx + a22 * dy) - a21 * (a11 * dx + a12 * dy) =
      (a11 * a22 * dy + -(a12 * a21 * dy)) + (a11 * a21 * dx + -(a21 * a11 * dx)) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add]
    simp only [Int.neg_add]
    ac_rfl
  have hR : (a11 * a22 - a12 * a21) * dy =
      a11 * a22 * dy + -(a12 * a21 * dy) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.neg_mul]
  have h0 : a11 * a21 * dx + -(a21 * a11 * dx) = 0 := by
    have hs : a11 * a21 * dx = a21 * a11 * dx := by ac_rfl
    rw [hs, Int.add_right_neg]
  rw [hL, h0, Int.add_zero, hR]

theorem term_tuple_bijective_triple_count (n : Nat) :
    n * (n * n) = n * n * n := by
  rw [Nat.mul_assoc]

theorem dispersion_gap_threshold (d s : Nat) (hs : s < d) :
    s <= d - 1 := by
  have h1 : s + 1 <= d := hs
  exact Nat.le_sub_of_add_le h1

theorem gap_one_extra_strict (disp nd : Nat) (h : nd + 1 <= disp) :
    nd < disp :=
  h

theorem inverse_law_right_cancel (x d : Int) :
    (x - d) + d = x := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem inverse_law_left_cancel (x d : Int) :
    (x + d) - d = x := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem col_map_k_coord (k : Nat) :
    k = k := rfl

theorem col_map_inj_fst_snd (j1 d1 k1 j2 d2 k2 : Nat)
    (h1 : j1 = j2) (h2 : d1 = d2) (h3 : k1 = k2) :
    (j1, d1, k1) = (j2, d2, k2) := by
  rw [h1, h2, h3]

theorem triple_eq_components (a1 b1 c1 a2 b2 c2 : Nat)
    (h : (a1, b1, c1) = (a2, b2, c2)) :
    a1 = a2 ∧ b1 = b2 ∧ c1 = c2 := by
  cases h
  exact ⟨rfl, rfl, rfl⟩

theorem affine_map_additive_part (a11 a12 x1 y1 x2 y2 : Int) :
    (a11 * x1 + a12 * y1) + (a11 * x2 + a12 * y2) =
    a11 * (x1 + x2) + a12 * (y1 + y2) := by
  simp only [Int.mul_add]
  ac_rfl

theorem det_multiplicative_scalar (c a11 a12 a21 a22 : Int) :
    (c * a11) * (c * a22) - (c * a12) * (c * a21) =
    (c * c) * (a11 * a22 - a12 * a21) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have h1 : (c * a11) * (c * a22) = c * c * (a11 * a22) := by ac_rfl
  have h2 : (c * a12) * (c * a21) = c * c * (a12 * a21) := by ac_rfl
  rw [h1, h2]

theorem det_transpose_invariant (a11 a12 a21 a22 : Int) :
    a11 * a22 - a21 * a12 = a11 * a22 - a12 * a21 := by
  have h : a21 * a12 = a12 * a21 := Int.mul_comm a21 a12
  rw [h]

theorem word_concat_assoc_len (l1 l2 l3 : Nat) :
    (l1 + l2) + l3 = l1 + (l2 + l3) :=
  Nat.add_assoc l1 l2 l3

theorem finite_quotient_bound (q a : Nat) (hq : 0 < q) (ha : 1 <= a) :
    1 <= q * a := by
  have h1 : 1 * 1 <= q * a := Nat.mul_le_mul hq ha
  simpa using h1

theorem marker_unique_pair_count (m : Nat) (hm : 2 <= m) :
    2 <= m * m := by
  have h1 : 1 <= m := Nat.le_trans (Nat.le_succ 1) hm
  have h2 : 2 * 1 <= m * m := Nat.mul_le_mul hm h1
  simpa using h2

theorem bool_bijective_and_marker (cBij mBij : Bool) :
    ((cBij && mBij) && cBij) = (cBij && mBij) := by
  cases cBij <;> cases mBij <;> rfl

end SquareTermMatrix
