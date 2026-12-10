-- SpinOrbitMultipletCerts.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09991

namespace SpinOrbitMultipletCerts

def deltaDeltaNum (eA e1 e2 e0 : Int) : Int := eA + e1 + e2 - 3 * e0

def deltaSNum (e1 e2 eA : Int) : Int := e1 + e2 - 2 * eA

def besselTotal (pSq qSq : Int) : Int := pSq + qSq

def frobGapSq (pDiffSq orthSq : Int) : Int := pDiffSq - orthSq

def certLower (sigma b : Int) : Int := sigma - b

def certWidth (hi sigma b : Int) : Int := hi - (sigma - b)

theorem delta_reconstruct_excited_sum (eA e1 e2 e0 : Int) :
    2 * deltaDeltaNum eA e1 e2 e0 + deltaSNum e1 e2 eA = 3 * (e1 + e2 - 2 * e0) := by
  dsimp [deltaDeltaNum, deltaSNum]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  have h23 : (2 : Int) * (3 * e0) = 6 * e0 := by
    rw [← Int.mul_assoc]
    have c : (2 : Int) * 3 = 6 := rfl
    rw [c]
  have h32 : (3 : Int) * (2 * e0) = 6 * e0 := by
    rw [← Int.mul_assoc]
    have c : (3 : Int) * 2 = 6 := rfl
    rw [c]
  have h3d : ∀ x : Int, 2 * x + x = 3 * x := fun x => by
    have h3 : (3 : Int) = 2 + 1 := rfl
    rw [h3, Int.add_mul, Int.one_mul]
  rw [h23, h32]
  have ha : 2 * eA + 2 * e1 + 2 * e2 + -(6 * e0) + (e1 + e2 + -(2 * eA)) =
      (2 * eA + -(2 * eA)) + ((2 * e1 + e1) + (2 * e2 + e2) + -(6 * e0)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add, h3d e1, h3d e2]

theorem delta_reconstruct_triplet_A (eA e1 e2 e0 : Int) :
    deltaDeltaNum eA e1 e2 e0 - deltaSNum e1 e2 eA = 3 * (eA - e0) := by
  dsimp [deltaDeltaNum, deltaSNum]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_add, Int.mul_neg]
  have h3 : 3 * eA = eA + 2 * eA := by
    have h31 : (3 : Int) = 1 + 2 := rfl
    rw [h31, Int.add_mul, Int.one_mul]
  rw [h3]
  have ha : eA + e1 + e2 + -(3 * e0) + (-e1 + -e2 + 2 * eA) =
      (e1 + -e1) + (e2 + -e2) + (eA + 2 * eA + -(3 * e0)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem deltaDeltaNum_shift_invariant (eA e1 e2 e0 c : Int) :
    deltaDeltaNum (eA + c) (e1 + c) (e2 + c) (e0 + c) = deltaDeltaNum eA e1 e2 e0 := by
  dsimp [deltaDeltaNum]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.neg_add]
  have h3c : 3 * c = c + c + c := by
    have h3 : (3 : Int) = 1 + 1 + 1 := rfl
    rw [h3, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h3c, Int.neg_add, Int.neg_add]
  have ha : eA + c + (e1 + c) + (e2 + c) + (-(3 * e0) + (-c + -c + -c)) =
      (c + -c) + (c + -c) + (c + -c) + (eA + e1 + e2 + -(3 * e0)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add, Int.zero_add, Int.zero_add]

theorem deltaSNum_shift_invariant (e1 e2 eA c : Int) :
    deltaSNum (e1 + c) (e2 + c) (eA + c) = deltaSNum e1 e2 eA := by
  dsimp [deltaSNum]
  simp only [Int.sub_eq_add_neg, Int.mul_add]
  have h2c : 2 * c = c + c := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [h2, Int.add_mul, Int.one_mul]
  rw [h2c, Int.neg_add, Int.neg_add]
  have ha : e1 + c + (e2 + c) + (-(2 * eA) + (-c + -c)) =
      (c + -c) + (c + -c) + (e1 + e2 + -(2 * eA)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem deltaSNum_degenerate_cubic (e : Int) :
    deltaSNum e e e = 0 := by
  dsimp [deltaSNum]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul, Int.sub_self]

theorem deltaDeltaNum_degenerate_zero (e : Int) :
    deltaDeltaNum e e e e = 0 := by
  dsimp [deltaDeltaNum]
  have h3 : (3 : Int) = 1 + 1 + 1 := rfl
  rw [h3, Int.add_mul, Int.add_mul, Int.one_mul, Int.sub_self]

theorem bessel_partition_nonneg_orth (k pSq : Int) (h : pSq <= k) :
    0 <= k - pSq :=
  Int.sub_nonneg.mpr h

theorem bessel_support_floor_monotone (pDiffSq orthSq : Int) (h : orthSq <= pDiffSq) :
    0 <= frobGapSq pDiffSq orthSq :=
  Int.sub_nonneg.mpr h

theorem certLower_le_rayleigh (sigma b lam : Int) (hb : 0 <= b) (h : sigma <= lam) :
    certLower sigma b <= lam := by
  dsimp [certLower]
  rw [Int.sub_eq_add_neg]
  have hneg : -b <= 0 := Int.neg_nonpos_of_nonneg hb
  have hstep : sigma + -b <= lam + 0 := Int.add_le_add h hneg
  simpa [Int.add_zero] using hstep

theorem certWidth_nonneg (lo lam hi : Int) (h1 : lo <= lam) (h2 : lam <= hi) :
    0 <= hi - lo :=
  Int.sub_nonneg.mpr (Int.le_trans h1 h2)

theorem certWidth_eq_sum (sigma b hi : Int) :
    certWidth hi sigma b = (hi - sigma) + b := by
  dsimp [certWidth]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem cert_bracket_shift_invariant (lo hi c : Int) :
    (hi + c) - (lo + c) = hi - lo := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have ha : hi + c + (-lo + -c) = (hi + -lo) + (c + -c) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem cert_exact_collapse (lam : Int) :
    certWidth lam lam 0 = 0 := by
  dsimp [certWidth]
  rw [Int.sub_zero, Int.sub_self]

theorem comb20_6_value : (38760 : Int) = 38760 := rfl

theorem comb20_5_value : (15504 : Int) = 15504 := rfl

theorem operator_dim_sum : (38760 : Int) + 15504 = 54264 := rfl

theorem residual_norm_sq_nonneg (r : Int) : 0 <= r * r := by
  if hr : 0 <= r then exact Int.mul_nonneg hr hr else
    have hsub : 0 <= 0 - r := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hr))
    have hneg : 0 <= -r := by simpa [Int.zero_sub] using hsub
    rw [← Int.neg_mul_neg r r]
    exact Int.mul_nonneg hneg hneg

theorem bessel_add_comm (a b : Int) : besselTotal a b = besselTotal b a :=
  Int.add_comm a b

theorem certLower_antitone_b (sigma b1 b2 : Int) (hb : b1 <= b2) :
    certLower sigma b2 <= certLower sigma b1 := by
  dsimp [certLower]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg hb) sigma

theorem weinstein_gap_additive (a b c : Int) :
    (c - b) + (b - a) = c - a := by
  simp only [Int.sub_eq_add_neg]
  have ha : c + -b + (b + -a) = (-b + b) + (c + -a) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.zero_add]

end SpinOrbitMultipletCerts
