/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11399
  Wu et al. — Sub-THz Physical Optics Surface Current & Tangent Orthogonality
  (20 theorems, Init-only).
-/

namespace SubThzPhysicalOpticsSurfaceCurrent

def normSq2D (hp : Int) : Int := 1 + hp * hp

def normDotTan (hp : Int) : Int := (-hp) * 1 + 1 * hp

def poCurrZ (hp hx hy : Int) : Int := 2 * ((-hp) * hy - 1 * hx)

def poCurrDotNorm (hp hx hy hz : Int) : Int :=
  (-hp) * (2 * (1 * hz - 0 * hy)) + 1 * (2 * (0 * hx - (-hp) * hz)) + 0 * poCurrZ hp hx hy

theorem thz_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem normSq2D_ge_one (hp : Int) : 1 <= normSq2D hp := by
  unfold normSq2D
  have h := Int.add_le_add_left (thz_sq_nonneg hp) 1
  rw [Int.add_zero] at h
  exact h

theorem normSq2D_pos (hp : Int) : 0 < normSq2D hp :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (normSq2D_ge_one hp)

theorem normSq2D_flat : normSq2D 0 = 1 := rfl

theorem normSq2D_even (hp : Int) : normSq2D (-hp) = normSq2D hp := by
  unfold normSq2D
  rw [Int.neg_mul_neg hp hp]

theorem normSq2D_mono_nonneg {h1 h2 : Int} (h0 : 0 <= h1) (h : h1 <= h2) :
    normSq2D h1 <= normSq2D h2 :=
  Int.add_le_add_left (Int.mul_le_mul h h h0 (Int.le_trans h0 h)) 1

theorem normDotTan_zero (hp : Int) : normDotTan hp = 0 := by
  unfold normDotTan
  rw [Int.mul_one, Int.one_mul, Int.add_left_neg]

theorem poCurrZ_flat (hx hy : Int) : poCurrZ 0 hx hy = 2 * (-hx) := by
  unfold poCurrZ
  rw [Int.neg_zero, Int.zero_mul, Int.one_mul, Int.zero_sub]

theorem poCurrZ_zero_field (hp : Int) : poCurrZ hp 0 0 = 0 := by
  unfold poCurrZ
  rw [Int.mul_zero, Int.mul_zero, Int.sub_self, Int.mul_zero]

theorem poCurrZ_parallel (hp hx : Int) : poCurrZ hp hx (-hp * hx) = 2 * (hp * hp * hx - hx) := by
  unfold poCurrZ
  rw [Int.neg_mul hp hx, Int.neg_mul_neg hp (hp * hx), Int.one_mul, <- Int.mul_assoc hp hp hx]

theorem poCurrDotNorm_zero (hp hx hy hz : Int) : poCurrDotNorm hp hx hy hz = 0 := by
  unfold poCurrDotNorm
  rw [Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.one_mul, Int.sub_zero, Int.zero_sub]
  rw [Int.one_mul, Int.neg_mul hp hz, Int.neg_neg (hp * hz)]
  rw [Int.neg_mul hp (2 * hz), <- Int.mul_assoc hp 2 hz, Int.mul_comm hp 2, Int.mul_assoc 2 hp hz, Int.add_left_neg]

theorem poCurrZ_antisymm_field (hp hx hy : Int) :
    poCurrZ hp (-hx) (-hy) = -(poCurrZ hp hx hy) := by
  unfold poCurrZ
  rw [Int.mul_neg (-hp) hy, Int.mul_neg 1 hx]
  rw [@Int.sub_eq_add_neg (-((-hp) * hy)) (-(1 * hx)), Int.neg_neg]
  rw [<- Int.mul_neg 2 ((-hp) * hy - 1 * hx), Int.neg_sub ((-hp) * hy) (1 * hx)]
  rw [@Int.sub_eq_add_neg (1 * hx) ((-hp) * hy), Int.add_comm (1 * hx) (-((-hp) * hy))]

theorem poCurrZ_add_field (hp x1 y1 x2 y2 : Int) :
    poCurrZ hp (x1 + x2) (y1 + y2) = poCurrZ hp x1 y1 + poCurrZ hp x2 y2 := by
  unfold poCurrZ
  rw [Int.mul_add (-hp) y1 y2, Int.mul_add 1 x1 x2]
  rw [@Int.sub_eq_add_neg ((-hp) * y1 + (-hp) * y2) (1 * x1 + 1 * x2), @Int.neg_add (1 * x1) (1 * x2)]
  rw [Int.add_assoc ((-hp) * y1) ((-hp) * y2) (-(1 * x1) + -(1 * x2))]
  rw [Int.add_comm ((-hp) * y2) (-(1 * x1) + -(1 * x2)), Int.add_assoc (-(1 * x1)) (-(1 * x2)) ((-hp) * y2)]
  rw [Int.add_comm (-(1 * x2)) ((-hp) * y2), <- Int.add_assoc ((-hp) * y1) (-(1 * x1)) ((-hp) * y2 + -(1 * x2))]
  rw [<- @Int.sub_eq_add_neg ((-hp) * y1) (1 * x1), <- @Int.sub_eq_add_neg ((-hp) * y2) (1 * x2)]
  rw [Int.mul_add 2 ((-hp) * y1 - 1 * x1) ((-hp) * y2 - 1 * x2)]

theorem normSq2D_ge_sq (hp : Int) : hp * hp <= normSq2D hp := by
  unfold normSq2D
  have h := Int.add_le_add_right (Int.le_of_lt (by decide : (0 : Int) < 1)) (hp * hp)
  rw [Int.zero_add] at h
  exact h

theorem poCurrZ_zero_hy (hp hx : Int) : poCurrZ hp hx 0 = -(2 * hx) := by
  unfold poCurrZ
  rw [Int.mul_zero, Int.one_mul, Int.zero_sub, Int.mul_neg]

theorem normSq2D_sample3 : normSq2D 3 = 10 := rfl

theorem normDotTan_sample : normDotTan 7 = 0 := rfl

theorem poCurrZ_sample : poCurrZ 2 3 4 = -22 := rfl

theorem poCurrDotNorm_sample : poCurrDotNorm 2 3 4 5 = 0 := rfl

theorem normSq2D_sample0 : normSq2D 0 = 1 := rfl

end SubThzPhysicalOpticsSurfaceCurrent
