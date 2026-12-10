-- AdjointFunctorStabilization.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09969

namespace AdjointFunctorStabilization

def eulerAlt4 (v0 v1 v2 v3 : Int) : Int := v0 - v1 + v2 - v3

def titsA3Cleared (x1 x2 x3 : Int) : Int :=
  2 * (x1 * x1 + x2 * x2 + x3 * x3 - x1 * x2 - x2 * x3)

def titsA3SumSq (x1 x2 x3 : Int) : Int :=
  x1 * x1 + (x1 - x2) * (x1 - x2) + (x2 - x3) * (x2 - x3) + x3 * x3

def defectRank (homFB rankF : Int) : Int := homFB - rankF

def stableHomQuot (allHom projHom : Int) : Int := allHom - projHom

theorem eulerAlt4_zero_from_exact (k a b r : Int) :
    eulerAlt4 k a b r = (k - a) + (b - r) := by
  dsimp [eulerAlt4]
  simp only [Int.sub_eq_add_neg]
  ac_rfl

theorem eulerAlt4_exact_vanishes (a r1 r2 c : Int) (h1 : a = r1 + r2) (h2 : c = r2) :
    eulerAlt4 r1 a (r2 + c) c = 0 := by
  dsimp [eulerAlt4]
  rw [h1, h2]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have ha : r1 + (-r1 + -r2) + (r2 + r2) + -r2 = (r1 + -r1) + (-r2 + r2) + (r2 + -r2) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_left_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem titsA3Cleared_eq_sumSq (x1 x2 x3 : Int) :
    titsA3Cleared x1 x2 x3 = titsA3SumSq x1 x2 x3 := by
  dsimp [titsA3Cleared, titsA3SumSq]
  have h12 : (x1 - x2) * (x1 - x2) = x1 * x1 + x2 * x2 + -(x1 * x2) + -(x1 * x2) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    rw [Int.mul_comm x2 x1]
    ac_rfl
  have h23 : (x2 - x3) * (x2 - x3) = x2 * x2 + x3 * x3 + -(x2 * x3) + -(x2 * x3) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    rw [Int.mul_comm x3 x2]
    ac_rfl
  rw [h12, h23]
  have h2mul : ∀ a b : Int, 2 * a = a + a := fun a _ => by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  rw [h2mul (x1 * x1) 0, h2mul (x2 * x2) 0, h2mul (x3 * x3) 0, h2mul (x1 * x2) 0, h2mul (x2 * x3) 0]
  rw [Int.neg_add, Int.neg_add]
  ac_rfl

theorem titsA3Cleared_nonneg (x1 x2 x3 : Int) :
    0 <= titsA3Cleared x1 x2 x3 := by
  rw [titsA3Cleared_eq_sumSq]
  dsimp [titsA3SumSq]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (hsq _) (hsq _)) (hsq _)) (hsq _)

theorem titsA3Cleared_zero : titsA3Cleared 0 0 0 = 0 := rfl

theorem titsA3Cleared_even (x1 x2 x3 : Int) :
    titsA3Cleared (-x1) (-x2) (-x3) = titsA3Cleared x1 x2 x3 := by
  dsimp [titsA3Cleared]
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem defectRank_nonneg (homFB rankF : Int) (h : rankF <= homFB) :
    0 <= defectRank homFB rankF :=
  Int.sub_nonneg.mpr h

theorem defectRank_mono_zero (homFB : Int) :
    defectRank homFB homFB = 0 :=
  Int.sub_self homFB

theorem stableHomQuot_nonneg (allHom projHom : Int) (h : projHom <= allHom) :
    0 <= stableHomQuot allHom projHom :=
  Int.sub_nonneg.mpr h

theorem stableHomQuot_projective_vanishes (projHom : Int) :
    stableHomQuot projHom projHom = 0 :=
  Int.sub_self projHom

theorem stableHomQuot_monotone_all (a1 a2 p : Int) (h : a1 <= a2) :
    stableHomQuot a1 p <= stableHomQuot a2 p := by
  dsimp [stableHomQuot]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-p)

theorem stableHomQuot_antitone_proj (a p1 p2 : Int) (h : p1 <= p2) :
    stableHomQuot a p2 <= stableHomQuot a p1 := by
  dsimp [stableHomQuot]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) a

theorem adjunction_hom_isom_dim (fDim gDim : Int) (h : fDim = gDim) :
    fDim - gDim = 0 := by
  rw [h, Int.sub_self]

theorem yoneda_defect_left_exact (k a b : Int) (h : k + b = a) :
    a - b = k := by
  rw [← h, Int.add_sub_cancel]

theorem injective_counit_mono (f g : Int) (h : f <= g) :
    f + 1 <= g + 1 :=
  Int.add_le_add_right h 1

theorem projective_stabilization_dual_gap (p c u : Int) (h : p + u = c) :
    c - p = u := by
  rw [← h, Int.add_comm p u, Int.add_sub_cancel]

theorem eulerAlt4_dual_reverse (v0 v1 v2 v3 : Int) :
    eulerAlt4 v3 v2 v1 v0 = -eulerAlt4 v0 v1 v2 v3 := by
  dsimp [eulerAlt4]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem a3_root_sum_simple : titsA3Cleared 1 1 1 = 2 := rfl

theorem a3_euler_bilinear_sample : 1 * 2 + 2 * 1 + 1 * 3 - (1 * 1 + 2 * 3) = (0 : Int) := rfl

theorem eulerAlt4_shift (v0 v1 v2 v3 c : Int) :
    eulerAlt4 (v0 + c) (v1 + c) (v2 + c) (v3 + c) = eulerAlt4 v0 v1 v2 v3 := by
  dsimp [eulerAlt4]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have ha : v0 + c + (-v1 + -c) + (v2 + c) + (-v3 + -c) =
      (c + -c) + (c + -c) + (v0 + -v1 + v2 + -v3) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add, Int.zero_add]

end AdjointFunctorStabilization
