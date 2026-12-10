namespace CantorvalCenterDist

theorem central_interval_nonempty (q : Int) (hq : 2 * q <= 1) :
    q <= 1 - q := by
  apply Int.le_of_sub_nonneg
  have h1 : (1 - q) - q = 1 - 2 * q := by
    simp only [Int.sub_eq_add_neg, Int.two_mul]
    simp only [Int.neg_add]
    ac_rfl
  rw [h1]
  exact Int.sub_nonneg_of_le hq

theorem gap_interval_width_identity (q den : Int) :
    den * (q - q * q) - den * (q * q) = den * (q - 2 * (q * q)) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.two_mul]
  simp only [Int.neg_add]
  ac_rfl

theorem subinterval_gap_nonempty (q den : Int) (hq : 2 * (q * q) < q) (hd : 0 < den) :
    den * (q * q) < den * (q - q * q) := by
  apply Int.lt_of_sub_pos
  rw [gap_interval_width_identity]
  exact Int.mul_pos hd (Int.sub_pos_of_lt hq)

theorem forbidden_L_bounds (c b r p L : Int)
    (h1 : c - b <= 2 * L) (h2 : c - r <= L) (h3 : p - b <= L) :
    c - b <= 2 * L ∧ c - r <= L ∧ p - b <= L :=
  ⟨h1, h2, h3⟩

theorem forbidden_U_bounds (d a r p U : Int)
    (h1 : 2 * U <= d - a) (h2 : U <= r - a) (h3 : U <= d - p) :
    2 * U <= d - a ∧ U <= r - a ∧ U <= d - p :=
  ⟨h1, h2, h3⟩

theorem forbidden_interval_nonempty (L U x : Int)
    (hL : L < x) (hU : x < U) :
    L < U :=
  Int.lt_trans hL hU

theorem overlap_chain_two_intervals (L1 U1 L2 U2 lam mu : Int)
    (h1 : L1 <= lam) (h2 : L2 < U1) (h3 : mu < U2) :
    L1 <= lam ∧ L2 < U1 ∧ mu < U2 :=
  ⟨h1, h2, h3⟩

theorem symmetry_left_right_gap (q q2 : Int) :
    (1 - q2) - (1 - q + q2) = (q - q2) - q2 := by
  have hL : (1 - q2) - (1 - q + q2) = q + (-(q2) + -(q2)) + (1 + -1) := by
    simp only [Int.sub_eq_add_neg]
    simp only [Int.neg_add, Int.neg_neg]
    ac_rfl
  have hR : (q - q2) - q2 = q + (-(q2) + -(q2)) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, hR, Int.add_right_neg, Int.add_zero]

theorem midpoint_symmetric_gap (a b c d : Int)
    (h : a + d = b + c) :
    d - a = (d - c) + (b - a) + (c - b) := by
  have _guard := h
  have hR : (d - c) + (b - a) + (c - b) = d - a + ((b + -b) + (c + -c)) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hR, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.add_zero]

theorem third_gap_tail_split (tailNext term tailCur : Int)
    (h : tailCur = term + tailNext) :
    tailCur - term = tailNext := by
  rw [h]
  have h1 : (term + tailNext) - term = tailNext + (term + -term) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [h1, Int.add_right_neg, Int.add_zero]

theorem f3_width_identity (q q3 : Int) :
    (q - q3) - (q - q * q + q3) = q * q - 2 * q3 := by
  have hL : (q - q3) - (q - q * q + q3) = q * q + (-(q3) + -(q3)) + (q + -q) := by
    simp only [Int.sub_eq_add_neg]
    simp only [Int.neg_add, Int.neg_neg]
    ac_rfl
  have hR : q * q - 2 * q3 = q * q + (-(q3) + -(q3)) := by
    simp only [Int.sub_eq_add_neg, Int.two_mul, Int.neg_add]
  rw [hL, hR, Int.add_right_neg, Int.add_zero]

theorem f5_width_identity (q q3 q4 q5 : Int) :
    (1 - q + q3 - q5) - (1 - q + q3 - q4 + q5) = q4 - 2 * q5 := by
  have hL : (1 - q + q3 - q5) - (1 - q + q3 - q4 + q5) =
      q4 + (-(q5) + -(q5)) + ((1 + -1) + (q + -q) + (q3 + -q3)) := by
    simp only [Int.sub_eq_add_neg]
    simp only [Int.neg_add, Int.neg_neg]
    ac_rfl
  have hR : q4 - 2 * q5 = q4 + (-(q5) + -(q5)) := by
    simp only [Int.sub_eq_add_neg, Int.two_mul, Int.neg_add]
  rw [hL, hR, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add, Int.add_zero]

theorem self_similar_shift_width (q2 s : Int) :
    (q2 + s) - s = q2 := by
  simp only [Int.sub_eq_add_neg]
  have h : (q2 + s) + -s = q2 + (s + -s) := by ac_rfl
  rw [h, Int.add_right_neg, Int.add_zero]

theorem third_scale_denominator_check : (1 : Nat) * 3 = 3 := rfl

theorem ifs_branch_count_at_third : (4 : Nat) + 9 = 13 := rfl

theorem difference_center_symmetric (x a b : Int) :
    ((a + b - x) - a) = b - x := by
  have hL : (a + b - x) - a = (b + -x) + (a + -a) := by
    simp only [Int.sub_eq_add_neg]
    ac_rfl
  rw [hL, Int.add_right_neg, Int.add_zero]
  rfl

theorem center_midpoint_invariance (p r x : Int) :
    (p + r - x) + x = p + r := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem upper_gap_nonempty (q2 half : Int) (h : q2 < half) (hp : 0 < q2) :
    0 < half - q2 := by
  have _guard := hp
  exact Int.sub_pos_of_lt h

theorem lower_gap_nonempty (q2 : Int) (h : 0 < q2) :
    q2 < 2 * q2 := by
  have h1 : 2 * q2 - q2 = q2 := by
    simp only [Int.sub_eq_add_neg]
    have hs : 2 * q2 = q2 + q2 := by rw [Int.two_mul]
    rw [hs, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  exact Int.lt_of_sub_pos (by rw [h1]; exact h)

theorem cantorval_overlap_chain_head (L1 U1 lam mu : Int)
    (h1 : L1 <= lam) (h2 : lam < mu) (h3 : mu < U1) :
    L1 < U1 :=
  Int.lt_of_le_of_lt h1 (Int.lt_trans h2 h3)

end CantorvalCenterDist
