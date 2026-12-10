-- LorentzPrefixCones.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09884

namespace LorentzPrefixCones

def minkInner2 (x0 x1 y0 y1 : Int) : Int := x1 * y1 - x0 * y0

def minkNorm2 (x0 x1 : Int) : Int := x1 * x1 - x0 * x0

def lorentzNegIp (x0 x1 y0 y1 : Int) : Int := x0 * y0 - x1 * y1

def boost0 (c s x0 x1 : Int) : Int := c * x0 + s * x1

def boost1 (c s x0 x1 : Int) : Int := s * x0 + c * x1

theorem reverse_cauchy_schwarz_lorentz (x0 x1 y0 y1 : Int) :
    (x0 * y0 - x1 * y1) * (x0 * y0 - x1 * y1) -
      (x0 * x0 - x1 * x1) * (y0 * y0 - y1 * y1) =
        (x0 * y1 - x1 * y0) * (x0 * y1 - x1 * y0) := by
  have expSq : ∀ a b : Int, (a - b) * (a - b) = a * a + b * b + -(2 * a * b) := fun a b => by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * a * b = a * b + b * a := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm b a]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [expSq (x0 * y0) (x1 * y1), expSq (x0 * y1) (x1 * y0)]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have e1 : x0 * y0 * (x0 * y0) = x0 * x0 * (y0 * y0) := by ac_rfl
  have e2 : x1 * y1 * (x1 * y1) = x1 * x1 * (y1 * y1) := by ac_rfl
  have e3 : x0 * y1 * (x0 * y1) = x0 * x0 * (y1 * y1) := by ac_rfl
  have e4 : x1 * y0 * (x1 * y0) = x1 * x1 * (y0 * y0) := by ac_rfl
  have e5 : 2 * (x0 * y0) * (x1 * y1) = 2 * x0 * x1 * y0 * y1 := by ac_rfl
  have e6 : 2 * (x0 * y1) * (x1 * y0) = 2 * x0 * x1 * y0 * y1 := by ac_rfl
  rw [e1, e2, e3, e4, e5, e6]
  have ha : x0 * x0 * (y0 * y0) + x1 * x1 * (y1 * y1) + -(2 * x0 * x1 * y0 * y1) +
      (-(x0 * x0 * (y0 * y0)) + x1 * x1 * (y0 * y0) + (x0 * x0 * (y1 * y1) + -(x1 * x1 * (y1 * y1)))) =
      (x0 * x0 * (y0 * y0) + -(x0 * x0 * (y0 * y0))) + (x1 * x1 * (y1 * y1) + -(x1 * x1 * (y1 * y1))) +
      (x0 * x0 * (y1 * y1) + x1 * x1 * (y0 * y0) + -(2 * x0 * x1 * y0 * y1)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem lorentz_hyperboloid_reverse_cs_ge1 (x0 x1 y0 y1 : Int)
    (hx : x0 * x0 - x1 * x1 = 1) (hy : y0 * y0 - y1 * y1 = 1) :
    1 <= lorentzNegIp x0 x1 y0 y1 * lorentzNegIp x0 x1 y0 y1 := by
  dsimp [lorentzNegIp]
  have hrcs := reverse_cauchy_schwarz_lorentz x0 x1 y0 y1
  rw [hx, hy, Int.mul_one] at hrcs
  have hsq : 0 <= (x0 * y1 - x1 * y0) * (x0 * y1 - x1 * y0) := by
    if h : 0 <= x0 * y1 - x1 * y0 then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - (x0 * y1 - x1 * y0) := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg (x0 * y1 - x1 * y0) (x0 * y1 - x1 * y0)]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  rw [← hrcs] at hsq
  exact Int.sub_nonneg.mp hsq

theorem lorentzNegIp_self_unit (x0 x1 : Int) (hx : x0 * x0 - x1 * x1 = 1) :
    lorentzNegIp x0 x1 x0 x1 = 1 := by
  dsimp [lorentzNegIp]
  exact hx

theorem lorentzNegIp_symm (x0 x1 y0 y1 : Int) :
    lorentzNegIp y0 y1 x0 x1 = lorentzNegIp x0 x1 y0 y1 := by
  dsimp [lorentzNegIp]
  rw [Int.mul_comm y0 x0, Int.mul_comm y1 x1]

theorem lorentzNegIp_eq_neg_minkInner2 (x0 x1 y0 y1 : Int) :
    lorentzNegIp x0 x1 y0 y1 = -minkInner2 x0 x1 y0 y1 := by
  dsimp [lorentzNegIp, minkInner2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem minkInner2_symm (x0 x1 y0 y1 : Int) :
    minkInner2 y0 y1 x0 x1 = minkInner2 x0 x1 y0 y1 := by
  dsimp [minkInner2]
  rw [Int.mul_comm y1 x1, Int.mul_comm y0 x0]

theorem minkInner2_self (x0 x1 : Int) :
    minkInner2 x0 x1 x0 x1 = minkNorm2 x0 x1 := rfl

theorem minkNorm2_neg (x0 x1 : Int) :
    minkNorm2 (-x0) (-x1) = minkNorm2 x0 x1 := by
  dsimp [minkNorm2]
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem minkNorm2_flip1 (x0 x1 : Int) :
    minkNorm2 x0 (-x1) = minkNorm2 x0 x1 := by
  dsimp [minkNorm2]
  rw [Int.neg_mul_neg]

theorem minkNorm2_scale (k x0 x1 : Int) :
    minkNorm2 (k * x0) (k * x1) = (k * k) * minkNorm2 x0 x1 := by
  dsimp [minkNorm2]
  have hm : ∀ t : Int, (k * t) * (k * t) = (k * k) * (t * t) := fun t => by ac_rfl
  rw [hm x1, hm x0, Int.mul_sub]

theorem boost_preserves_minkInner2 (c s x0 x1 y0 y1 : Int) (hcs : c * c - s * s = 1) :
    minkInner2 (boost0 c s x0 x1) (boost1 c s x0 x1) (boost0 c s y0 y1) (boost1 c s y0 y1) =
      minkInner2 x0 x1 y0 y1 := by
  dsimp [minkInner2, boost0, boost1]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add]
  have e1 : s * x0 * (s * y0) = s * s * (x0 * y0) := by ac_rfl
  have e2 : c * x1 * (c * y1) = c * c * (x1 * y1) := by ac_rfl
  have e3 : s * x0 * (c * y1) = c * s * (x0 * y1) := by ac_rfl
  have e4 : c * x1 * (s * y0) = c * s * (x1 * y0) := by ac_rfl
  have f1 : c * x0 * (c * y0) = c * c * (x0 * y0) := by ac_rfl
  have f2 : s * x1 * (s * y1) = s * s * (x1 * y1) := by ac_rfl
  have f3 : c * x0 * (s * y1) = c * s * (x0 * y1) := by ac_rfl
  have f4 : s * x1 * (c * y0) = c * s * (x1 * y0) := by ac_rfl
  rw [e1, e2, e3, e4, f1, f2, f3, f4]
  have ha : s * s * (x0 * y0) + c * s * (x1 * y0) + (c * s * (x0 * y1) + c * c * (x1 * y1)) +
      (-(c * c * (x0 * y0)) + -(c * s * (x1 * y0)) + (-(c * s * (x0 * y1)) + -(s * s * (x1 * y1)))) =
      (c * c + -(s * s)) * (x1 * y1) + -((c * c + -(s * s)) * (x0 * y0)) +
      (c * s * (x0 * y1) + -(c * s * (x0 * y1))) + (c * s * (x1 * y0) + -(c * s * (x1 * y0))) := by
    rw [Int.add_mul, Int.add_mul, Int.neg_mul, Int.neg_mul, Int.neg_add, Int.neg_neg]
    ac_rfl
  have hcs2 : c * c + -(s * s) = 1 := by
    rw [Int.sub_eq_add_neg] at hcs
    exact hcs
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero, hcs2, Int.one_mul, Int.one_mul]

theorem boost0_identity (x0 x1 : Int) : boost0 1 0 x0 x1 = x0 := by
  dsimp [boost0]
  rw [Int.one_mul, Int.zero_mul, Int.add_zero]

theorem boost1_identity (x0 x1 : Int) : boost1 1 0 x0 x1 = x1 := by
  dsimp [boost1]
  rw [Int.zero_mul, Int.one_mul, Int.zero_add]

theorem pythag_lorentz_3_5_4 : minkNorm2 5 4 = -(3 * 3) := rfl

theorem pythag_lorentz_5_13_12 : minkNorm2 13 12 = -(5 * 5) := rfl

theorem pythag_lorentz_unit_5_4 : (5 : Int) * 5 - 4 * 4 = 3 * 3 := rfl

theorem lorentz_hyp_unit_1_0 : minkNorm2 1 0 = -1 := rfl

theorem lorentzNegIp_origin (x0 x1 : Int) : lorentzNegIp x0 x1 1 0 = x0 := by
  dsimp [lorentzNegIp]
  rw [Int.mul_one, Int.mul_zero, Int.sub_zero]

theorem lorentzNegIp_scale_left (k x0 x1 y0 y1 : Int) :
    lorentzNegIp (k * x0) (k * x1) y0 y1 = k * lorentzNegIp x0 x1 y0 y1 := by
  dsimp [lorentzNegIp]
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_sub]

theorem prefix_prob_monotone (p q : Int) (hp : 0 <= p) (hq : q <= 1) :
    p * q <= p := by
  simpa [Int.mul_one] using Int.mul_le_mul_of_nonneg_left hq hp

end LorentzPrefixCones
