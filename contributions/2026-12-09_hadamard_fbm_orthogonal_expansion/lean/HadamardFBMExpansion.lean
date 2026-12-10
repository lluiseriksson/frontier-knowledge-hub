-- HadamardFBMExpansion.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09912

namespace HadamardFBMExpansion

def hfbmNormNum (t : Int) : Int := t * t

def legNormSqInv (i : Int) : Int := 2 * i + 1

def shiftedLeg1 (u : Int) : Int := 2 * u - 1

def shiftedLeg2 (u : Int) : Int := 6 * u * u - 6 * u + 1

def volterraGap (tot s : Int) : Int := tot - s

theorem shiftedLeg1_zero : shiftedLeg1 0 = -1 := rfl

theorem shiftedLeg1_one : shiftedLeg1 1 = 1 := rfl

theorem shiftedLeg2_zero : shiftedLeg2 0 = 1 := rfl

theorem shiftedLeg2_one : shiftedLeg2 1 = 1 := rfl

theorem volterra_trace_p01_sum : (1 : Int) * 10 + 3 * 1 = 13 := rfl

theorem hfbmNormNum_nonneg (t : Int) : 0 <= hfbmNormNum t := by
  dsimp [hfbmNormNum]
  if h : 0 <= t then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg t t]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem hfbmNormNum_scale (c t : Int) :
    hfbmNormNum (c * t) = (c * c) * hfbmNormNum t := by
  dsimp [hfbmNormNum]
  ac_rfl

theorem legNormSqInv_pos (i : Int) (hi : 0 <= i) :
    0 < legNormSqInv i := by
  dsimp [legNormSqInv]
  have h2 : 0 <= 2 * i := Int.mul_nonneg (by decide : (0 : Int) <= 2) hi
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (by
    have hz := Int.add_le_add_right h2 1
    rw [Int.zero_add] at hz
    exact hz)

theorem legNormSqInv_strictMono (i j : Int) (h : i < j) :
    legNormSqInv i < legNormSqInv j := by
  dsimp [legNormSqInv]
  have hij : i + 1 <= j := h
  have h2 : 2 * i + 2 <= 2 * j := by
    have hm := Int.mul_le_mul_of_nonneg_left hij (by decide : (0 : Int) <= 2)
    rw [Int.mul_add, Int.mul_one] at hm
    exact hm
  have h1 : 2 * i + 1 < 2 * i + 2 := by
    have ha := Int.add_lt_add_left (by decide : (1 : Int) < 2) (2 * i)
    exact ha
  exact Int.lt_of_lt_of_le h1 (Int.add_le_add_right h2 1 |> fun x =>
    Int.le_trans h2 (by
      have h0 := Int.add_le_add_left (by decide : (0 : Int) <= 1) (2 * j)
      rw [Int.add_zero] at h0
      exact h0))

theorem legNormSqInv_step (i : Int) :
    legNormSqInv (i + 1) = legNormSqInv i + 2 := by
  dsimp [legNormSqInv]
  rw [Int.mul_add, Int.mul_one]
  ac_rfl

theorem legNormSqInv_adj_sum (i : Int) :
    legNormSqInv i + legNormSqInv (i + 1) = 4 * (i + 1) := by
  rw [legNormSqInv_step]
  dsimp [legNormSqInv]
  have c4 : (4 : Int) = 2 + 2 := rfl
  have c2 : (1 : Int) + 1 = 2 := rfl
  rw [c4, Int.add_mul, Int.mul_add, Int.mul_one]
  have ha : 2 * i + 1 + (2 * i + 1 + 2) = 2 * i + 2 * i + (1 + 1 + 2) := by ac_rfl
  rw [ha, c2]
  ac_rfl

theorem shiftedLeg1_mid (u : Int) (h : 2 * u = 1) :
    shiftedLeg1 u = 0 := by
  dsimp [shiftedLeg1]
  rw [h, Int.sub_self]

theorem shiftedLeg1_refl (u : Int) :
    shiftedLeg1 (1 - u) = -shiftedLeg1 u := by
  dsimp [shiftedLeg1]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one, Int.neg_add, Int.neg_neg]
  have c2 : (2 : Int) + -1 = 1 := rfl
  have ha : 2 + -(2 * u) + -1 = -(2 * u) + (2 + -1) := by ac_rfl
  rw [ha, c2]

theorem shiftedLeg2_refl (u : Int) :
    shiftedLeg2 (1 - u) = shiftedLeg2 u := by
  dsimp [shiftedLeg2]
  have hsq : (1 - u) * (1 - u) = 1 + u * u + -(2 * u) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
    have h2 : 2 * u = u + u := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [Int.mul_assoc 6 (1 - u) (1 - u), hsq]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg, Int.mul_one]
  have h6 : 6 * (2 * u) = 6 * u + 6 * u := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.mul_add]
  have h6c : (6 : Int) + -6 = 0 := rfl
  rw [h6, Int.neg_add]
  have ha : 6 + 6 * (u * u) + (-(6 * u) + -(6 * u)) + (-6 + 6 * u) + 1 =
      (6 + -6) + (6 * u + -(6 * u)) + 6 * (u * u) + -(6 * u) + 1 := by ac_rfl
  rw [ha, h6c, Int.add_right_neg, Int.zero_add, Int.zero_add, Int.mul_assoc 6 u u]

theorem shiftedLeg2_alt_form (u : Int) :
    2 * shiftedLeg2 u = 3 * shiftedLeg1 u * shiftedLeg1 u - 1 := by
  dsimp [shiftedLeg2, shiftedLeg1]
  have hsq : (2 * u - 1) * (2 * u - 1) = 4 * (u * u) + 1 + -(4 * u) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
    have h4a : 2 * u * (2 * u) = 4 * (u * u) := by
      have c4 : (4 : Int) = 2 * 2 := rfl
      rw [c4]
      ac_rfl
    have h4b : 2 * u + 2 * u = 4 * u := by
      have c4 : (4 : Int) = 2 + 2 := rfl
      rw [c4, Int.add_mul]
    rw [h4a, ← Int.add_assoc, Int.add_assoc (4 * (u * u)) (-(2 * u)) (-(2 * u))]
    have hn : -(2 * u) + -(2 * u) = -(4 * u) := by
      rw [← Int.neg_add, h4b]
    rw [hn]
    ac_rfl
  rw [Int.mul_assoc 3 (2 * u - 1) (2 * u - 1), hsq]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
  have c12a : 3 * (4 * (u * u)) = 2 * (6 * u * u) := by
    have heq : (3 : Int) * 4 = 2 * 6 := rfl
    rw [← Int.mul_assoc, heq]
    ac_rfl
  have c12b : 3 * (4 * u) = 2 * (6 * u) := by
    have heq : (3 : Int) * 4 = 2 * 6 := rfl
    rw [← Int.mul_assoc, heq, Int.mul_assoc]
  have c2 : (3 : Int) + -1 = 2 := rfl
  rw [c12a, c12b]
  have ha : 2 * (6 * u * u) + 3 + -(2 * (6 * u)) + -1 =
      2 * (6 * u * u) + -(2 * (6 * u)) + (3 + -1) := by ac_rfl
  rw [ha, c2]

theorem shiftedLeg2_lower_bound (u : Int) :
    -1 <= 2 * shiftedLeg2 u := by
  rw [shiftedLeg2_alt_form, Int.sub_eq_add_neg]
  have hsq : 0 <= shiftedLeg1 u * shiftedLeg1 u := by
    if h : 0 <= shiftedLeg1 u then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - shiftedLeg1 u := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg (shiftedLeg1 u) (shiftedLeg1 u)]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  rw [Int.mul_assoc 3 (shiftedLeg1 u) (shiftedLeg1 u)]
  have h3 : 0 <= 3 * (shiftedLeg1 u * shiftedLeg1 u) := Int.mul_nonneg (by decide : (0 : Int) <= 3) hsq
  have ha := Int.add_le_add_right h3 (-1)
  rw [Int.zero_add] at ha
  exact ha

theorem shiftedLeg_P1_P2_prod_refl (u : Int) :
    shiftedLeg1 (1 - u) * shiftedLeg2 (1 - u) = -(shiftedLeg1 u * shiftedLeg2 u) := by
  rw [shiftedLeg1_refl, shiftedLeg2_refl, Int.neg_mul]

theorem volterraGap_antitone (tot s c : Int) (hc : 0 <= c) :
    volterraGap tot (s + c) <= volterraGap tot s := by
  dsimp [volterraGap]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have hle := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hc) (-s)
  rw [Int.add_zero] at hle
  exact Int.add_le_add_left hle tot

theorem volterraGap_add_partial (tot s : Int) :
    volterraGap tot s + s = tot := by
  dsimp [volterraGap]
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem volterra_bilinear_nonneg (t tau : Int) (ht : 0 <= t) (htau : 0 <= tau) :
    0 <= t * tau :=
  Int.mul_nonneg ht htau

end HadamardFBMExpansion
