-- FinetuningAccuracyRecovery.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09948

namespace FinetuningAccuracyRecovery

def lossDiff (la1 lb1 : Int) : Int := lb1 - la1

def calibExcess (l1 lStar : Int) : Int := l1 - lStar

def errorMixCost (den u lc le : Int) : Int := (den - u) * lc + u * le

def nativeGain (e0 e1 : Int) : Int := e0 - e1

def archGain (e0 e1 i0 i1 : Int) : Int := (e0 - e1) - (i0 - i1)

theorem lossDiff_eq_calib_minus_bayes (la1 laStar lb1 lbStar : Int) :
    lossDiff la1 lb1 = (calibExcess lb1 lbStar - calibExcess la1 laStar) - (laStar - lbStar) := by
  dsimp [lossDiff, calibExcess]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : lb1 + -la1 = lb1 + -lbStar + (-la1 + laStar) + (-laStar + lbStar) := by
    have hz : lb1 + -lbStar + (-la1 + laStar) + (-laStar + lbStar) =
        (-lbStar + lbStar) + (laStar + -laStar) + (lb1 + -la1) := by ac_rfl
    rw [hz, Int.add_left_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]
  exact ha

theorem calibExcess_nonneg (l1 lStar : Int) (h : lStar <= l1) :
    0 <= calibExcess l1 lStar :=
  Int.sub_nonneg.mpr h

theorem calibExcess_optimal_zero (lStar : Int) :
    calibExcess lStar lStar = 0 :=
  Int.sub_self lStar

theorem lossDiff_pure_calibration (la1 lb1 lStar : Int) :
    lossDiff la1 lb1 = calibExcess lb1 lStar - calibExcess la1 lStar := by
  have h := lossDiff_eq_calib_minus_bayes la1 lStar lb1 lStar
  rw [Int.sub_self, Int.sub_zero] at h
  exact h

theorem nativeGain_eq_search_plus_arch (e0 e1 i0 i1 : Int) :
    nativeGain e0 e1 = (i0 - i1) + archGain e0 e1 i0 i1 := by
  dsimp [nativeGain, archGain]
  simp only [Int.sub_eq_add_neg]
  have ha : i0 + -i1 + (e0 + -e1 + -(i0 + -i1)) = (i0 + -i1 + -(i0 + -i1)) + (e0 + -e1) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem archGain_exact_search_parity (e0 e1 i : Int) :
    archGain e0 e1 i i = nativeGain e0 e1 := by
  dsimp [archGain, nativeGain]
  rw [Int.sub_self, Int.sub_zero]

theorem archGain_zero_of_matched (e i0 i1 : Int) :
    archGain e e i0 i1 = -(i0 - i1) := by
  dsimp [archGain]
  rw [Int.sub_self, Int.zero_sub]

theorem errorMixCost_slope_diff (den u lc le : Int) :
    errorMixCost den u lc le = den * lc + u * (le - lc) := by
  dsimp [errorMixCost]
  rw [Int.sub_mul, Int.mul_sub]
  simp only [Int.sub_eq_add_neg]
  ac_rfl

theorem errorMixCost_monotone_u (den u1 u2 lc le : Int) (hle : lc <= le) (hu : u1 <= u2) :
    errorMixCost den u1 lc le <= errorMixCost den u2 lc le := by
  rw [errorMixCost_slope_diff, errorMixCost_slope_diff]
  have hd : 0 <= le - lc := Int.sub_nonneg.mpr hle
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hu hd) (den * lc)

theorem errorMixCost_zero_err (den lc le : Int) :
    errorMixCost den 0 lc le = den * lc := by
  dsimp [errorMixCost]
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem errorMixCost_all_err (den lc le : Int) :
    errorMixCost den den lc le = den * le := by
  dsimp [errorMixCost]
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem errorMixCost_nonneg (den u lc le : Int) (hu0 : 0 <= u) (hud : u <= den)
    (hlc : 0 <= lc) (hle : 0 <= le) :
    0 <= errorMixCost den u lc le := by
  dsimp [errorMixCost]
  exact Int.add_nonneg (Int.mul_nonneg (Int.sub_nonneg.mpr hud) hlc) (Int.mul_nonneg hu0 hle)

theorem prop_reversal_brier_gap :
    (1 : Int) * 234 > 192 := by decide

theorem nativeGain_antisymm (e0 e1 : Int) :
    nativeGain e1 e0 = -nativeGain e0 e1 := by
  dsimp [nativeGain]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem nativeGain_telescope3 (e0 e1 e2 : Int) :
    nativeGain e0 e1 + nativeGain e1 e2 = nativeGain e0 e2 := by
  dsimp [nativeGain]
  simp only [Int.sub_eq_add_neg]
  have ha : e0 + -e1 + (e1 + -e2) = (-e1 + e1) + (e0 + -e2) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.zero_add]

theorem calibExcess_monotone (l1 l2 lStar : Int) (h : l1 <= l2) :
    calibExcess l1 lStar <= calibExcess l2 lStar := by
  dsimp [calibExcess]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-lStar)

theorem lossDiff_self (l : Int) : lossDiff l l = 0 := Int.sub_self l

theorem brier_square_nonneg (y p : Int) : 0 <= (1 - y * p) * (1 - y * p) := by
  if h : 0 <= 1 - y * p then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - (1 - y * p) := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg (1 - y * p) (1 - y * p)]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem error_cost_linear_add_lc (den u lc1 lc2 le : Int) :
    errorMixCost den u (lc1 + lc2) (le + lc2) = errorMixCost den u lc1 le + den * lc2 := by
  rw [errorMixCost_slope_diff, errorMixCost_slope_diff]
  have hd : le + lc2 - (lc1 + lc2) = le - lc1 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
    have ha : le + lc2 + (-lc1 + -lc2) = (le + -lc1) + (lc2 + -lc2) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  rw [hd, Int.mul_add]
  ac_rfl

theorem accuracy_gap_unit_margin : 5 - 3 = (2 : Int) := rfl

end FinetuningAccuracyRecovery
