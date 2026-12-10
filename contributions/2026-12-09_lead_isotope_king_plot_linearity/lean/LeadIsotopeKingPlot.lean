-- LeadIsotopeKingPlot.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09964

namespace LeadIsotopeKingPlot

def isotopeShift (kNms kSms mu f dr2 : Int) : Int :=
  (kNms + kSms) * mu + f * dr2

def kingSlopeCleared (f1 f2 x y k1 k2 : Int) : Int :=
  f1 * y - (f2 * x + (f1 * k2 - f2 * k1))

def det3King (x1 y1 x2 y2 x3 y3 : Int) : Int :=
  x1 * (y2 - y3) - y1 * (x2 - x3) + (x2 * y3 - x3 * y2)

def muDiff (invMa invMbp : Int) : Int := invMa - invMbp

theorem isotopeShift_additive (kNms kSms f mu1 mu2 r1 r2 : Int) :
    isotopeShift kNms kSms mu1 f r1 + isotopeShift kNms kSms mu2 f r2 =
      isotopeShift kNms kSms (mu1 + mu2) f (r1 + r2) := by
  dsimp [isotopeShift]
  rw [Int.mul_add, Int.mul_add]
  ac_rfl

theorem isotopeShift_antisymm (kNms kSms mu f dr2 : Int) :
    isotopeShift kNms kSms (-mu) f (-dr2) = -isotopeShift kNms kSms mu f dr2 := by
  dsimp [isotopeShift]
  rw [Int.mul_neg, Int.mul_neg, Int.neg_add]

theorem isotopeShift_pure_field (kNms kSms f dr2 : Int) :
    isotopeShift kNms kSms 0 f dr2 = f * dr2 := by
  dsimp [isotopeShift]
  rw [Int.mul_zero, Int.zero_add]

theorem isotopeShift_pure_mass (kNms kSms mu f : Int) :
    isotopeShift kNms kSms mu f 0 = (kNms + kSms) * mu := by
  dsimp [isotopeShift]
  rw [Int.mul_zero, Int.add_zero]

theorem kingSlopeCleared_vanishes (f1 f2 k1 k2 mu r : Int) :
    kingSlopeCleared f1 f2 (k1 * mu + f1 * r) (k2 * mu + f2 * r) k1 k2 =
      (f1 * k2 - f2 * k1) * (mu - 1) := by
  dsimp [kingSlopeCleared]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have ha : f1 * (k2 * mu) + f1 * (f2 * r) + (-(f2 * (k1 * mu)) + -(f2 * (f1 * r)) + (-(f1 * k2) + f2 * k1)) =
      (f1 * (k2 * mu) + -(f2 * (k1 * mu)) + (-(f1 * k2) + f2 * k1)) + (f1 * (f2 * r) + -(f2 * (f1 * r))) := by ac_rfl
  have hfr : f1 * (f2 * r) + -(f2 * (f1 * r)) = 0 := by
    have heq : f2 * (f1 * r) = f1 * (f2 * r) := by ac_rfl
    rw [heq, Int.add_right_neg]
  rw [ha, hfr, Int.add_zero]
  rw [Int.mul_one, Int.mul_one, ← Int.mul_assoc f1 k2 mu, ← Int.mul_assoc f2 k1 mu]

theorem kingSlopeCleared_normalized_vanishes (f1 f2 k1 k2 r : Int) :
    kingSlopeCleared f1 f2 (k1 + f1 * r) (k2 + f2 * r) k1 k2 = 0 := by
  have h := kingSlopeCleared_vanishes f1 f2 k1 k2 1 r
  rw [Int.mul_one, Int.mul_one, Int.sub_self, Int.mul_zero] at h
  exact h

theorem det3King_collinear_line (a b x1 x2 x3 : Int) :
    det3King x1 (a * x1 + b) x2 (a * x2 + b) x3 (a * x3 + b) = 0 := by
  dsimp [det3King]
  have h1 : a * x2 + b - (a * x3 + b) = a * (x2 - x3) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.mul_add, Int.mul_neg]
    have ha : a * x2 + b + (-(a * x3) + -b) = (b + -b) + (a * x2 + -(a * x3)) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.zero_add]
  have h2 : x2 * (a * x3 + b) - x3 * (a * x2 + b) = b * (x2 - x3) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.neg_add]
    have hm : x3 * (a * x2) = x2 * (a * x3) := by ac_rfl
    have ha : x2 * (a * x3) + x2 * b + (-(x3 * (a * x2)) + -(x3 * b)) =
        (x2 * (a * x3) + -(x3 * (a * x2))) + (x2 * b + -(x3 * b)) := by ac_rfl
    rw [ha, hm, Int.add_right_neg, Int.zero_add, Int.mul_comm x2 b, Int.mul_comm x3 b, Int.mul_neg]
  rw [h1, h2]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have hre : x1 * (a * x2) + -(x1 * (a * x3)) + (-(a * x1 * x2) + -(b * x2) + (a * x1 * x3 + b * x3)) +
      (b * x2 + -(b * x3)) =
      (x1 * (a * x2) + -(a * x1 * x2)) + (-(x1 * (a * x3)) + a * x1 * x3) +
      (-(b * x2) + b * x2) + (b * x3 + -(b * x3)) := by ac_rfl
  have c1 : x1 * (a * x2) + -(a * x1 * x2) = 0 := by
    have heq : a * x1 * x2 = x1 * (a * x2) := by ac_rfl
    rw [heq, Int.add_right_neg]
  have c2 : -(x1 * (a * x3)) + a * x1 * x3 = 0 := by
    have heq : a * x1 * x3 = x1 * (a * x3) := by ac_rfl
    rw [heq, Int.add_left_neg]
  rw [hre, c1, c2, Int.add_left_neg, Int.add_right_neg, Int.add_zero, Int.add_zero, Int.add_zero]

theorem det3King_perm12 (x1 y1 x2 y2 x3 y3 : Int) :
    det3King x2 y2 x1 y1 x3 y3 = -det3King x1 y1 x2 y2 x3 y3 := by
  dsimp [det3King]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem muDiff_telescope (iA iB iC : Int) :
    muDiff iA iB + muDiff iB iC = muDiff iA iC := by
  dsimp [muDiff]
  simp only [Int.sub_eq_add_neg]
  have ha : iA + -iB + (iB + -iC) = (-iB + iB) + (iA + -iC) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.zero_add]

theorem muDiff_self (iA : Int) : muDiff iA iA = 0 := Int.sub_self iA

theorem muDiff_antisymm (iA iB : Int) : muDiff iB iA = -muDiff iA iB := by
  dsimp [muDiff]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem muDiff_pos_of_gt (iA iB : Int) (h : iB < iA) : 0 < muDiff iA iB :=
  Int.sub_pos.mpr h

theorem pb_283_mass_shift_sum : (-570 : Int) + 306 = -264 := rfl

theorem pb_field_shift_283_scaled : (1814 : Int) <= 2212 := by decide

theorem field_shift_monotone_dr2 (kNms kSms mu f r1 r2 : Int) (hf : 0 <= f) (hr : r1 <= r2) :
    isotopeShift kNms kSms mu f r1 <= isotopeShift kNms kSms mu f r2 := by
  dsimp [isotopeShift]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hr hf) _

theorem field_shift_strict_dr2 (kNms kSms mu f r1 r2 : Int) (hf : 0 < f) (hr : r1 < r2) :
    isotopeShift kNms kSms mu f r1 < isotopeShift kNms kSms mu f r2 := by
  dsimp [isotopeShift]
  exact Int.add_lt_add_left (Int.mul_lt_mul_of_pos_left hr hf) _

theorem nonlinear_king_res_neg_even (eps : Int) : (-eps) * (-eps) = eps * eps :=
  Int.neg_mul_neg eps eps

theorem nonlinear_king_res_nonneg (eps : Int) : 0 <= eps * eps := by
  if h : 0 <= eps then exact Int.mul_nonneg h h else
    have hp : 0 < 0 - eps := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    rw [← Int.neg_mul_neg eps eps]
    exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)

theorem king_slope_scale_f (s f1 f2 : Int) :
    (s * f2) * f1 = f2 * (s * f1) := by ac_rfl

theorem charge_radius_zero_diff : muDiff 208 208 = 0 := rfl

end LeadIsotopeKingPlot
