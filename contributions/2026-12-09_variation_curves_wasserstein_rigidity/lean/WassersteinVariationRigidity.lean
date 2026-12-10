-- WassersteinVariationRigidity.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09885

namespace WassersteinVariationRigidity

def partLen3 (l0 l1 l2 l3 : Int) : Int := (l1 - l0) + (l2 - l1) + (l3 - l2)

def comonotoneGap (x1 x2 y1 y2 : Int) : Int :=
  ((x1 - y2) * (x1 - y2) + (x2 - y1) * (x2 - y1)) -
    ((x1 - y1) * (x1 - y1) + (x2 - y2) * (x2 - y2))

def convexBlend (t T e1 e2 : Int) : Int := (T - t) * e1 + t * e2

def varEnergyStep (step pNorm : Int) : Int := step * pNorm

theorem partLen3_telescopes (l0 l1 l2 l3 : Int) :
    partLen3 l0 l1 l2 l3 = l3 - l0 := by
  dsimp [partLen3]
  simp only [Int.sub_eq_add_neg]
  have ha : l1 + -l0 + (l2 + -l1) + (l3 + -l2) =
      l3 + -l0 + (l1 + -l1) + (l2 + -l2) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem partLen3_unit : partLen3 0 1 2 3 = 3 := rfl

theorem partLen3_zero_loop (l0 l1 l2 : Int) :
    partLen3 l0 l1 l2 l0 = 0 := by
  rw [partLen3_telescopes, Int.sub_self]

theorem partLen3_scale (k l0 l1 l2 l3 : Int) :
    partLen3 (k * l0) (k * l1) (k * l2) (k * l3) = k * partLen3 l0 l1 l2 l3 := by
  rw [partLen3_telescopes, partLen3_telescopes, Int.mul_sub]

theorem comonotoneGap_factor (x1 x2 y1 y2 : Int) :
    comonotoneGap x1 x2 y1 y2 = 2 * (x2 - x1) * (y2 - y1) := by
  dsimp [comonotoneGap]
  have expSq : ∀ a b : Int, (a - b) * (a - b) = a * a + b * b + -(2 * a * b) := fun a b => by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * a * b = a * b + b * a := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm b a]
    rw [h2, Int.neg_add]
    ac_rfl
  rw [expSq x1 y2, expSq x2 y1, expSq x1 y1, expSq x2 y2]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : x1 * x1 + y2 * y2 + -(2 * x1 * y2) + (x2 * x2 + y1 * y1 + -(2 * x2 * y1)) +
      (-(x1 * x1) + -(y1 * y1) + 2 * x1 * y1 + (-(x2 * x2) + -(y2 * y2) + 2 * x2 * y2)) =
      (x1 * x1 + -(x1 * x1)) + (x2 * x2 + -(x2 * x2)) + (y1 * y1 + -(y1 * y1)) + (y2 * y2 + -(y2 * y2)) +
      (2 * x2 * y2 + 2 * x1 * y1 + -(2 * x1 * y2) + -(2 * x2 * y1)) := by ac_rfl
  rw [ha]
  simp only [Int.add_right_neg, Int.zero_add]
  simp only [Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
  have hm1 : 2 * x2 * y2 = 2 * (x2 * y2) := Int.mul_assoc 2 x2 y2
  have hm2 : 2 * x1 * y1 = 2 * (x1 * y1) := Int.mul_assoc 2 x1 y1
  have hm3 : 2 * x1 * y2 = 2 * (x1 * y2) := Int.mul_assoc 2 x1 y2
  have hm4 : 2 * x2 * y1 = 2 * (x2 * y1) := Int.mul_assoc 2 x2 y1
  have hb1 : 2 * x2 * y2 + 2 * x1 * y1 + -(2 * x1 * y2) + -(2 * x2 * y1) =
      2 * (x2 * y2) + -(2 * (x2 * y1)) + (-(2 * (x1 * y2)) + 2 * (x1 * y1)) := by
    rw [hm1, hm2, hm3, hm4]
    ac_rfl
  rw [hb1]
  have k1 : 2 * (x2 * y2) = 2 * x2 * y2 := (Int.mul_assoc 2 x2 y2).symm
  have k2 : 2 * (x2 * y1) = 2 * x2 * y1 := (Int.mul_assoc 2 x2 y1).symm
  have k3 : 2 * (x1 * y2) = 2 * x1 * y2 := (Int.mul_assoc 2 x1 y2).symm
  have k4 : 2 * (x1 * y1) = 2 * x1 * y1 := (Int.mul_assoc 2 x1 y1).symm
  rw [k1, k2, k3, k4]
  ac_rfl

theorem comonotoneGap_nonneg (x1 x2 y1 y2 : Int) (hx : x1 <= x2) (hy : y1 <= y2) :
    0 <= comonotoneGap x1 x2 y1 y2 := by
  rw [comonotoneGap_factor]
  exact Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.sub_nonneg.mpr hx))
    (Int.sub_nonneg.mpr hy)

theorem comonotoneGap_eq_zero_x (x y1 y2 : Int) :
    comonotoneGap x x y1 y2 = 0 := by
  rw [comonotoneGap_factor, Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem comonotoneGap_eq_zero_y (x1 x2 y : Int) :
    comonotoneGap x1 x2 y y = 0 := by
  rw [comonotoneGap_factor, Int.sub_self, Int.mul_zero]

theorem comonotoneGap_symm_both (x1 x2 y1 y2 : Int) :
    comonotoneGap x2 x1 y2 y1 = comonotoneGap x1 x2 y1 y2 := by
  rw [comonotoneGap_factor, comonotoneGap_factor]
  have fx : x1 - x2 = -(x2 - x1) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  have fy : y1 - y2 = -(y2 - y1) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [fx, fy, Int.mul_neg 2 (x2 - x1), Int.neg_mul_neg]

theorem convexBlend_lower (t T e1 e2 : Int) (ht : 0 <= t) (_htT : t <= T) (he : e1 <= e2) :
    T * e1 <= convexBlend t T e1 e2 := by
  dsimp [convexBlend]
  have hc : T * e1 = (T - t) * e1 + t * e1 := by
    rw [← Int.add_mul, Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]
  rw [hc]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left he ht) ((T - t) * e1)

theorem convexBlend_upper (t T e1 e2 : Int) (_ht : 0 <= t) (htT : t <= T) (he : e1 <= e2) :
    convexBlend t T e1 e2 <= T * e2 := by
  dsimp [convexBlend]
  have hTt : 0 <= T - t := Int.sub_nonneg.mpr htT
  have hc : T * e2 = (T - t) * e2 + t * e2 := by
    rw [← Int.add_mul, Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]
  rw [hc]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left he hTt) (t * e2)

theorem convexBlend_diag (t T e : Int) :
    convexBlend t T e e = T * e := by
  dsimp [convexBlend]
  rw [← Int.add_mul, Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem convexBlend_endpoint_0 (T e1 e2 : Int) :
    convexBlend 0 T e1 e2 = T * e1 := by
  dsimp [convexBlend]
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem convexBlend_endpoint_T (T e1 e2 : Int) :
    convexBlend T T e1 e2 = T * e2 := by
  dsimp [convexBlend]
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem varEnergyStep_add (s1 s2 p : Int) :
    varEnergyStep s1 p + varEnergyStep s2 p = varEnergyStep (s1 + s2) p := by
  dsimp [varEnergyStep]
  rw [← Int.add_mul]

theorem varEnergyStep_nonneg (s p : Int) (hs : 0 <= s) (hp : 0 <= p) :
    0 <= varEnergyStep s p :=
  Int.mul_nonneg hs hp

theorem varEnergyStep_monotone_s (s1 s2 p : Int) (hp : 0 <= p) (hs : s1 <= s2) :
    varEnergyStep s1 p <= varEnergyStep s2 p :=
  Int.mul_le_mul_of_nonneg_right hs hp

theorem varEnergyStep_monotone_p (s p1 p2 : Int) (hs : 0 <= s) (hp : p1 <= p2) :
    varEnergyStep s p1 <= varEnergyStep s p2 :=
  Int.mul_le_mul_of_nonneg_left hp hs

theorem partLen3_sub_monotone (a b : Int) (h : a <= b) : 0 <= b - a :=
  Int.sub_nonneg.mpr h

theorem split_action_3_exact : (1 : Int) + 2 = 3 := rfl

end WassersteinVariationRigidity
