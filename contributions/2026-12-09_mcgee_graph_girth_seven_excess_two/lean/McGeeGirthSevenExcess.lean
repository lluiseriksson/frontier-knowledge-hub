-- McGeeGirthSevenExcess.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09916

namespace McGeeGirthSevenExcess

def mooreGirth7 (d : Int) : Int :=
  1 + d + d * (d - 1) + d * (d - 1) * (d - 1)

def cubicQd (d x : Int) : Int :=
  x * x * x + x * x - 2 * (d - 1) * x + (1 - d)

def excessGap (d : Int) : Int :=
  (d - 1) * (d * d - 2)

theorem mooreGirth7_d3 : mooreGirth7 3 = 22 := rfl

theorem mcGee_order_excess2 : mooreGirth7 3 + 2 = 24 := rfl

theorem mcGee_gap_at_d3 :
    mooreGirth7 3 + 2 - 1 - 3 * 3 = excessGap 3 := rfl

theorem mcGee_edges_d3 : (3 : Int) * 24 = 2 * 36 := rfl

theorem mooreGirth7_d4 : mooreGirth7 4 = 53 := rfl

theorem mooreGirth7_d5 : mooreGirth7 5 = 106 := rfl

theorem excessGap_d3 : excessGap 3 = 14 := rfl

theorem cubicQd_eval_d3_two : cubicQd 3 2 = 2 := rfl

theorem mooreGirth7_poly_form (d : Int) :
    mooreGirth7 d = 1 + d * (d * d - d + 1) := by
  dsimp [mooreGirth7]
  have hsq : (d - 1) * (d - 1) = d * d + 1 + -(d + d) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.mul_one, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [Int.mul_assoc d (d - 1) (d - 1), hsq]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one, Int.neg_add]
  have ha : 1 + d + (d * d + -d) + (d * (d * d) + d + (-(d * d) + -(d * d))) =
      1 + (d * (d * d) + -(d * d) + d + (d + -d) + (d * d + -(d * d))) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem cubicQd_at_zero (d : Int) :
    cubicQd d 0 = 1 - d := by
  dsimp [cubicQd]
  simp only [Int.mul_zero, Int.zero_add, Int.sub_zero]

theorem cubicQd_at_one (d : Int) :
    cubicQd d 1 = 5 - 3 * d := by
  dsimp [cubicQd]
  simp only [Int.mul_one]
  have h1 : 1 + 1 - 2 * (d - 1) + (1 - d) = 5 - 3 * d := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
    have h2 : -(2 * d + -(2 * 1)) = -(2 * d) + 2 := by
      rw [Int.neg_add, Int.neg_neg, Int.mul_one]
    rw [h2]
    have h3 : 1 + 1 + (-(2 * d) + 2) + (1 + -d) = (1 + 1 + 2 + 1) + (-(2 * d) + -d) := by ac_rfl
    have h5 : (1 : Int) + 1 + 2 + 1 = 5 := rfl
    have h3d : 3 * d = 2 * d + d := by
      have c3 : (3 : Int) = 2 + 1 := rfl
      rw [c3, Int.add_mul, Int.one_mul]
    rw [h3, h5, h3d, Int.neg_add]
  exact h1

theorem cubicQd_at_neg_one (d : Int) :
    cubicQd d (-1) = d - 1 := by
  dsimp [cubicQd]
  simp only [Int.sub_eq_add_neg, Int.mul_neg, Int.mul_add, Int.mul_one, Int.zero_add, Int.neg_add, Int.neg_neg]
  have h2d : 2 * d + -d = d := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  have ha : 2 * d + -2 + (1 + -d) = (2 * d + -d) + (-2 + 1) := by ac_rfl
  have hm1 : (-2 : Int) + 1 = -1 := rfl
  rw [ha, h2d, hm1]

theorem cubicQd_neg1_add_zero (d : Int) :
    cubicQd d (-1) + cubicQd d 0 = 0 := by
  rw [cubicQd_at_neg_one, cubicQd_at_zero, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have ha : d + -1 + (1 + -d) = (d + -d) + (-1 + 1) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem cubicQd_row_sum_at_d (d : Int) :
    cubicQd d d = d * d * d - d * d + d + 1 := by
  dsimp [cubicQd]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have h2 : 2 * d * d = d * d + d * d := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul]
  have hm1 : 2 * 1 * d = d + d := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.one_mul]
  have hc1 : d * d + (-(d * d) + -(d * d)) = -(d * d) := by
    rw [← Int.add_assoc, Int.add_right_neg, Int.zero_add]
  have hc2 : d + d + -d = d := by
    rw [Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [h2, Int.neg_add, hm1]
  have hL : d * d * d + d * d + (-(d * d) + -(d * d) + (d + d)) + (1 + -d) =
      d * d * d + (d * d + (-(d * d) + -(d * d))) + (d + d + -d) + 1 := by ac_rfl
  rw [hL, hc1, hc2]

theorem excessGap_nonneg (d : Int) (hd : 2 <= d) :
    0 <= excessGap d := by
  dsimp [excessGap]
  have h1 : 0 <= d - 1 := Int.sub_nonneg.mpr (Int.le_trans (by decide : (1 : Int) <= 2) hd)
  have hd0 : 0 <= d := Int.le_trans (by decide : (0 : Int) <= 2) hd
  have hdd : 4 <= d * d := Int.mul_le_mul hd hd (by decide : (0 : Int) <= 2) hd0
  have h2 : 0 <= d * d - 2 := Int.sub_nonneg.mpr (Int.le_trans (by decide : (2 : Int) <= 4) hdd)
  exact Int.mul_nonneg h1 h2

theorem excessGap_pos (d : Int) (hd : 2 <= d) :
    0 < excessGap d := by
  dsimp [excessGap]
  have h1 : 0 < d - 1 := Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (1 : Int) < 2) hd)
  have hd0 : 0 <= d := Int.le_trans (by decide : (0 : Int) <= 2) hd
  have hdd : 4 <= d * d := Int.mul_le_mul hd hd (by decide : (0 : Int) <= 2) hd0
  have h2 : 0 < d * d - 2 := Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (2 : Int) < 4) hdd)
  exact Int.mul_pos h1 h2

theorem excessGap_monotone (d1 d2 : Int) (h1 : 2 <= d1) (h12 : d1 <= d2) :
    excessGap d1 <= excessGap d2 := by
  dsimp [excessGap]
  have h1p : 0 <= d1 - 1 := Int.sub_nonneg.mpr (Int.le_trans (by decide : (1 : Int) <= 2) h1)
  have h01 : 0 <= d1 := Int.le_trans (by decide : (0 : Int) <= 2) h1
  have h02 : 0 <= d2 := Int.le_trans h01 h12
  have hdd1 : 4 <= d1 * d1 := Int.mul_le_mul h1 h1 (by decide : (0 : Int) <= 2) h01
  have h2p : 0 <= d2 * d2 - 2 :=
    Int.sub_nonneg.mpr (Int.le_trans (by decide : (2 : Int) <= 4) (Int.le_trans hdd1 (Int.mul_le_mul h12 h12 h01 h02)))
  have ha : d1 - 1 <= d2 - 1 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact Int.add_le_add_right h12 (-1)
  have hb : d1 * d1 - 2 <= d2 * d2 - 2 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact Int.add_le_add_right (Int.mul_le_mul h12 h12 h01 h02) (-2)
  exact Int.mul_le_mul ha hb (Int.sub_nonneg.mpr (Int.le_trans (by decide : (2 : Int) <= 4) hdd1))
    (Int.le_trans h1p ha)

theorem moore_even_for_odd_deg (k : Int) :
    mooreGirth7 (2 * k + 1) = 2 * (1 + k + (2 * k + 1) * k * (2 * k + 1)) := by
  dsimp [mooreGirth7]
  have h1 : (2 * k + 1) - 1 = 2 * k := by
    rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [h1]
  have ha : 1 + (2 * k + 1) + (2 * k + 1) * (2 * k) + (2 * k + 1) * (2 * k) * (2 * k) =
      (1 + 1 + 2 * k) + ((2 * k + 1) * (2 * k) * 1 + (2 * k + 1) * (2 * k) * (2 * k)) := by
    rw [Int.mul_one]
    ac_rfl
  have hb : (2 * k + 1) * (2 * k) * 1 + (2 * k + 1) * (2 * k) * (2 * k) =
      2 * ((2 * k + 1) * k * (2 * k + 1)) := by
    rw [← Int.mul_add, Int.add_comm 1 (2 * k)]
    ac_rfl
  have h2 : (1 : Int) + 1 + 2 * k = 2 * (1 + k) := by
    have c2 : (1 : Int) + 1 = 2 := rfl
    rw [c2, Int.mul_add, Int.mul_one]
  rw [ha, hb, h2, ← Int.mul_add]

theorem odd_deg_excess3_odd (k : Int) :
    (2 * k + 1) * (mooreGirth7 (2 * k + 1) + 3) =
      2 * ((2 * k + 1) * (2 + k + (2 * k + 1) * k * (2 * k + 1)) + k) + 1 := by
  rw [moore_even_for_odd_deg]
  have h3 : (3 : Int) = 2 * 1 + 1 := rfl
  have h21 : 2 * (1 + k + (2 * k + 1) * k * (2 * k + 1)) + 2 * 1 =
      2 * (2 + k + (2 * k + 1) * k * (2 * k + 1)) := by
    rw [← Int.mul_add]
    have hadd : (1 + k + (2 * k + 1) * k * (2 * k + 1)) + 1 = 2 + k + (2 * k + 1) * k * (2 * k + 1) := by
      have c2 : (1 : Int) + 1 = 2 := rfl
      rw [Int.add_comm (1 + k + (2 * k + 1) * k * (2 * k + 1)) 1, ← Int.add_assoc, ← Int.add_assoc, c2]
    rw [hadd]
  rw [h3, ← Int.add_assoc, h21, Int.mul_add, Int.mul_one]
  have hm : (2 * k + 1) * (2 * (2 + k + (2 * k + 1) * k * (2 * k + 1))) =
      2 * ((2 * k + 1) * (2 + k + (2 * k + 1) * k * (2 * k + 1))) := by ac_rfl
  rw [hm, ← Int.add_assoc, ← Int.mul_add]

theorem odd_deg_excess4_even (k : Int) :
    (2 * k + 1) * (mooreGirth7 (2 * k + 1) + 4) =
      2 * ((2 * k + 1) * (3 + k + (2 * k + 1) * k * (2 * k + 1))) := by
  rw [moore_even_for_odd_deg]
  have h4 : (4 : Int) = 2 * 2 := rfl
  have h22 : 2 * (1 + k + (2 * k + 1) * k * (2 * k + 1)) + 2 * 2 =
      2 * (3 + k + (2 * k + 1) * k * (2 * k + 1)) := by
    rw [← Int.mul_add]
    have hadd : (1 + k + (2 * k + 1) * k * (2 * k + 1)) + 2 = 3 + k + (2 * k + 1) * k * (2 * k + 1) := by
      have c3 : (1 : Int) + 2 = 3 := rfl
      rw [Int.add_comm (1 + k + (2 * k + 1) * k * (2 * k + 1)) 2]
      have hs : 2 + (1 + k + (2 * k + 1) * k * (2 * k + 1)) = (2 + 1) + k + (2 * k + 1) * k * (2 * k + 1) := by ac_rfl
      have c21 : (2 : Int) + 1 = 3 := rfl
      rw [hs, c21]
    rw [hadd]
  rw [h4, h22]
  ac_rfl

end McGeeGirthSevenExcess
