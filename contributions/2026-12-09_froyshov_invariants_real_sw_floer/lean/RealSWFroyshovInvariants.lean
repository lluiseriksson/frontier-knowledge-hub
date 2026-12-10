-- RealSWFroyshovInvariants.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09893

namespace RealSWFroyshovInvariants

def specShift (dX m n : Int) : Int := dX - m - n

def joCobSum (a b : Int) : Int := a + a + (-b) + (-a + -a + b)

def joAsymSum (wPm wQm wPc wQc : Int) : Int := 2 * wPm - wQm - 2 * wPc + wQc

def milnorNum (p q r : Int) : Int := (p - 1) * (q - 1) * (r - 1)

def dedekindRecip (p q : Int) : Int := p * p + q * q + 1 - 3 * p * q

theorem milnorNum_2_3_11 : milnorNum 2 3 11 = 20 := rfl

theorem milnorNum_2_7_27 : milnorNum 2 7 27 = 156 := rfl

theorem dedekindRecip_3_11 : dedekindRecip 3 11 = 32 := rfl

theorem dedekindRecip_7_27 : dedekindRecip 7 27 = 212 := rfl

theorem joCobSum_eq_zero (a b : Int) :
    joCobSum a b = 0 := by
  dsimp [joCobSum]
  have ha : a + a + -b + (-a + -a + b) = (a + -a) + (a + -a) + (-b + b) := by ac_rfl
  rw [ha]
  simp only [Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem joCobSum_scale (k a b : Int) :
    joCobSum (k * a) (k * b) = 0 :=
  joCobSum_eq_zero (k * a) (k * b)

theorem joAsymSum_cancel_eq (p q : Int) :
    joAsymSum p q p q = 0 := by
  dsimp [joAsymSum]
  simp only [Int.sub_eq_add_neg]
  have ha : 2 * p + -q + -(2 * p) + q = (2 * p + -(2 * p)) + (-q + q) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem joAsymSum_linearity (wPm wQm wPc wQc : Int) :
    joAsymSum wPm wQm wPc wQc = 2 * (wPm - wPc) - (wQm - wQc) := by
  dsimp [joAsymSum]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem joAsymSum_neg_orientation (wPm wQm wPc wQc : Int) :
    joAsymSum (-wPm) (-wQm) (-wPc) (-wQc) = -joAsymSum wPm wQm wPc wQc := by
  dsimp [joAsymSum]
  simp only [Int.sub_eq_add_neg, Int.mul_neg, Int.neg_add, Int.neg_neg]

theorem specShift_zero (dX : Int) :
    specShift dX 0 0 = dX := by
  dsimp [specShift]
  rw [Int.sub_zero, Int.sub_zero]

theorem specShift_compose (dX m1 n1 m2 n2 : Int) :
    specShift (specShift dX m1 n1) m2 n2 = specShift dX (m1 + m2) (n1 + n2) := by
  dsimp [specShift]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem specShift_swap_mn (dX m n : Int) :
    specShift dX n m = specShift dX m n := by
  dsimp [specShift]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem specShift_add (dX dY m1 n1 m2 n2 : Int) :
    specShift (dX + dY) (m1 + m2) (n1 + n2) = specShift dX m1 n1 + specShift dY m2 n2 := by
  dsimp [specShift]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem specShift_neg (dX m n : Int) :
    specShift (-dX) (-m) (-n) = -specShift dX m n := by
  dsimp [specShift]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]

theorem dedekindRecip_symm (p q : Int) :
    dedekindRecip q p = dedekindRecip p q := by
  dsimp [dedekindRecip]
  have hm : 3 * q * p = 3 * p * q := by ac_rfl
  rw [Int.add_comm (q * q) (p * p), hm]

theorem dedekindRecip_diag (p : Int) :
    dedekindRecip p p = 1 - p * p := by
  dsimp [dedekindRecip]
  have h3 : 3 * p * p = p * p + p * p + p * p := by
    have c3 : (3 : Int) = 1 + 1 + 1 := rfl
    simp only [c3, Int.add_mul, Int.one_mul]
  rw [h3, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_add]
  have ha : p * p + p * p + 1 + (-(p * p) + -(p * p) + -(p * p)) =
      (p * p + -(p * p)) + (p * p + -(p * p)) + (1 + -(p * p)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem dedekindRecip_unit_p1 (q : Int) :
    dedekindRecip 1 q = (q - 1) * (q - 2) := by
  dsimp [dedekindRecip]
  have hfac : (q - 1) * (q - 2) = q * q + 2 + -(3 * q) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.neg_add, Int.neg_neg]
    have h3 : 3 * q = q * 2 + q := by
      have c3 : (3 : Int) = 2 + 1 := rfl
      rw [c3, Int.add_mul, Int.one_mul, Int.mul_comm 2 q]
    rw [h3, Int.neg_add]
    ac_rfl
  rw [hfac, Int.sub_eq_add_neg]
  have c2 : (1 : Int) + q * q + 1 = q * q + 2 := by
    have h11 : (1 : Int) + 1 = 2 := rfl
    have ha : 1 + q * q + 1 = q * q + (1 + 1) := by ac_rfl
    rw [ha, h11]
  rw [c2]

theorem milnorNum_nonneg (p q r : Int) (hp : 1 <= p) (hq : 1 <= q) (hr : 1 <= r) :
    0 <= milnorNum p q r := by
  dsimp [milnorNum]
  exact Int.mul_nonneg (Int.mul_nonneg (Int.sub_nonneg.mpr hp) (Int.sub_nonneg.mpr hq)) (Int.sub_nonneg.mpr hr)

theorem milnorNum_perm12 (p q r : Int) :
    milnorNum q p r = milnorNum p q r := by
  dsimp [milnorNum]
  rw [Int.mul_comm (q - 1) (p - 1)]

theorem milnorNum_zero_of_one (q r : Int) :
    milnorNum 1 q r = 0 := by
  dsimp [milnorNum]
  rw [Int.zero_mul, Int.zero_mul]

end RealSWFroyshovInvariants
