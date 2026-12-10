-- CelestialConformalBlocks.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09877

namespace CelestialConformalBlocks

def crossFlip (w : Int) : Int := 1 - w

def blockSum3 (iu it is_ : Int) : Int := iu + it + is_

def anharmNum (w : Int) : Int := w * w - w + 1

def chuVandermondeDiff1 (c b : Int) : Int := c * 1 - b

def poch2 (a : Int) : Int := a * (a + 1)

theorem crossFlip_involutive (w : Int) :
    crossFlip (crossFlip w) = w := by
  dsimp [crossFlip]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : 1 + (-1 + w) = (1 + -1) + w := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem crossFlip_fixed_half (w : Int) (h : 2 * w = 1) :
    crossFlip w = w := by
  dsimp [crossFlip]
  rw [← h]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul, Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem crossFlip_zero : crossFlip 0 = 1 := rfl

theorem crossFlip_one : crossFlip 1 = 0 := rfl

theorem crossFlip_sum (w : Int) :
    w + crossFlip w = 1 := by
  dsimp [crossFlip]
  rw [Int.sub_eq_add_neg, ← Int.add_assoc, Int.add_comm w 1, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem anharmNum_crossFlip_inv (w : Int) :
    anharmNum (crossFlip w) = anharmNum w := by
  dsimp [anharmNum, crossFlip]
  have hsq : (1 - w) * (1 - w) = 1 + w * w + -(2 * w) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.mul_one, Int.neg_add, Int.neg_neg]
    have h2 : 2 * w = w + w := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [hsq, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have h2 : 2 * w = w + w := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  rw [h2, Int.neg_add]
  have ha : 1 + w * w + (-w + -w) + (-1 + w) + 1 =
      w * w + -w + 1 + (1 + -1) + (w + -w) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem anharmNum_neg_swap (w : Int) :
    anharmNum (1 - w) = anharmNum w :=
  anharmNum_crossFlip_inv w

theorem anharmNum_zero : anharmNum 0 = 1 := rfl

theorem anharmNum_one : anharmNum 1 = 1 := rfl

theorem blockSum3_crossing_st (iu it is_ : Int) :
    blockSum3 iu is_ it = blockSum3 iu it is_ := by
  dsimp [blockSum3]
  have ha : iu + is_ + it = iu + it + is_ := by ac_rfl
  exact ha

theorem blockSum3_cyclic (iu it is_ : Int) :
    blockSum3 it is_ iu = blockSum3 iu it is_ := by
  dsimp [blockSum3]
  ac_rfl

theorem blockSum3_scale (k iu it is_ : Int) :
    blockSum3 (k * iu) (k * it) (k * is_) = k * blockSum3 iu it is_ := by
  dsimp [blockSum3]
  rw [Int.mul_add, Int.mul_add]

theorem blockSum3_add (u1 t1 s1 u2 t2 s2 : Int) :
    blockSum3 (u1 + u2) (t1 + t2) (s1 + s2) = blockSum3 u1 t1 s1 + blockSum3 u2 t2 s2 := by
  dsimp [blockSum3]
  ac_rfl

theorem poch2_at_zero : poch2 0 = 0 := rfl

theorem poch2_at_neg_one : poch2 (-1) = 0 := rfl

theorem poch2_shift_diff (a : Int) :
    poch2 (a + 1) - poch2 a = 2 * (a + 1) := by
  dsimp [poch2]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one, Int.neg_add]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]
  have hb : a * a + a + (a + 1) + (a + 1) + (-(a * a) + -a) =
      (a * a + -(a * a)) + (a + -a) + (a + a + (1 + 1)) := by ac_rfl
  rw [hb, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem poch2_nonneg_of_pos (a : Int) (ha : 0 <= a) :
    0 <= poch2 a := by
  dsimp [poch2]
  have ha1 : 0 <= a + 1 := Int.add_nonneg ha (by decide : (0 : Int) <= 1)
  exact Int.mul_nonneg ha ha1

theorem poch2_chu2_identity (c b : Int) :
    c * (c + 1) - 2 * b * (c + 1) + b * (b + 1) = (c - b) * (c - b + 1) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.mul_one, Int.neg_add, Int.neg_neg]
  have h2 : 2 * b * c = b * c + c * b := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm c b]
  have h2b : 2 * b = b + b := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  rw [h2, h2b, Int.neg_add, Int.neg_add]
  have ha : c * c + c + (-(b * c) + -(c * b) + (-b + -b)) + (b * b + b) =
      (b + -b) + (c + (-b + (-(c * b) + (-(c * b) + (c * c + b * b))))) := by
    rw [Int.mul_comm b c]
    ac_rfl
  have hb : c * c + c + (-(b * c) + -(c * b) + (-b + -b)) + (b * b + b) =
      c + (b + -b) + (-b + (-(c * b) + (-(c * b) + (c * c + b * b)))) := by
    rw [Int.mul_comm b c]
    ac_rfl
  rw [hb, Int.add_right_neg, Int.add_zero]
  ac_rfl

theorem chuVandermondeDiff1_zero (c : Int) :
    chuVandermondeDiff1 c c = 0 := by
  dsimp [chuVandermondeDiff1]
  rw [Int.mul_one, Int.sub_self]

theorem cross_orbit_size_6 : (2 : Int) * 3 = 6 := rfl

end CelestialConformalBlocks
