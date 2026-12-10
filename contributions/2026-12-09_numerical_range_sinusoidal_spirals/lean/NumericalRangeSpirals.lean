-- NumericalRangeSpirals.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09900

namespace NumericalRangeSpirals

def spiralDualNum (qNum : Int) : Int := -qNum

def spiralDualDen (qNum qDen : Int) : Int := qNum + qDen

def kippenhahnDet2 (x y : Int) : Int := 1 - (x * x + y * y)

def jordan3MinPoly (t : Int) : Int := 2 * t * t * t - t

def spiralDeg (m n : Int) : Int := m * n

theorem spiralDual_fixed_minus2 :
    (-2 : Int) * spiralDualDen (-2) 1 = spiralDualNum (-2) := rfl

theorem spiralDual_circle_cardioid :
    (2 : Int) * spiralDualNum 1 = -(1 * spiralDualDen 1 1) := rfl

theorem spiralDual_parabola_circle :
    (1 : Int) * spiralDualNum (-1) = spiralDualDen (-1) 2 := rfl

theorem kippenhahnDet2_center : kippenhahnDet2 0 0 = 1 := rfl

theorem jordan3MinPoly_zero : jordan3MinPoly 0 = 0 := rfl

theorem jordan3MinPoly_at_1 : jordan3MinPoly 1 = 1 := rfl

theorem spiralDual_involutive_num (qNum : Int) :
    spiralDualNum (spiralDualNum qNum) = qNum := by
  dsimp [spiralDualNum]
  exact Int.neg_neg qNum

theorem spiralDual_involutive_den (qNum qDen : Int) :
    spiralDualNum qNum + spiralDualDen qNum qDen = qDen := by
  dsimp [spiralDualNum, spiralDualDen]
  rw [← Int.add_assoc, Int.add_left_neg, Int.zero_add]

theorem kippenhahnDet2_unit_circle (x y : Int) (h : x * x + y * y = 1) :
    kippenhahnDet2 x y = 0 := by
  dsimp [kippenhahnDet2]
  rw [h, Int.sub_self]

theorem kippenhahnDet2_interior_pos (x y : Int) (h : x * x + y * y < 1) :
    0 < kippenhahnDet2 x y := by
  dsimp [kippenhahnDet2]
  exact Int.sub_pos.mpr h

theorem kippenhahnDet2_symm (x y : Int) :
    kippenhahnDet2 y x = kippenhahnDet2 x y := by
  dsimp [kippenhahnDet2]
  rw [Int.add_comm (y * y) (x * x)]

theorem kippenhahnDet2_conj (x y : Int) :
    kippenhahnDet2 x (-y) = kippenhahnDet2 x y := by
  dsimp [kippenhahnDet2]
  rw [Int.neg_mul_neg]

theorem kippenhahnDet2_bound_1 (x y : Int) :
    kippenhahnDet2 x y <= 1 := by
  dsimp [kippenhahnDet2]
  have sq_nn : ∀ t : Int, 0 <= t * t := fun t => by
    if h : 0 <= t then exact Int.mul_nonneg h h else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge h)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  have hsum := Int.add_nonneg (sq_nn x) (sq_nn y)
  rw [Int.sub_eq_add_neg]
  have ha := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hsum) 1
  rw [Int.add_zero] at ha
  exact ha

theorem kippenhahnDet2_scale_pythag (r x y : Int) (h : x * x + y * y = r * r) :
    r * r - (x * x + y * y) = 0 := by
  rw [h, Int.sub_self]

theorem jordan3MinPoly_odd (t : Int) :
    jordan3MinPoly (-t) = -jordan3MinPoly t := by
  dsimp [jordan3MinPoly]
  have hm : 2 * (-t) * (-t) = 2 * t * t := by
    rw [Int.mul_neg 2 t, Int.neg_mul_neg]
  rw [hm, Int.mul_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]

theorem jordan3MinPoly_factor (t : Int) :
    jordan3MinPoly t = t * (2 * t * t - 1) := by
  dsimp [jordan3MinPoly]
  rw [Int.mul_sub, Int.mul_one]
  have hm : 2 * t * t * t = t * (2 * t * t) := by ac_rfl
  rw [hm]

theorem spiralDeg_comm (m n : Int) :
    spiralDeg n m = spiralDeg m n := by
  dsimp [spiralDeg]
  exact Int.mul_comm n m

theorem spiralDeg_pos (m n : Int) (hm : 0 < m) (hn : 0 < n) :
    0 < spiralDeg m n :=
  Int.mul_pos hm hn

theorem spiralDeg_monotone_m (m1 m2 n : Int) (hn : 0 <= n) (hm : m1 <= m2) :
    spiralDeg m1 n <= spiralDeg m2 n :=
  Int.mul_le_mul_of_nonneg_right hm hn

theorem spiralDeg_linear_step (m n : Int) :
    spiralDeg (m + 1) n = spiralDeg m n + n := by
  dsimp [spiralDeg]
  rw [Int.add_mul, Int.one_mul]

end NumericalRangeSpirals
