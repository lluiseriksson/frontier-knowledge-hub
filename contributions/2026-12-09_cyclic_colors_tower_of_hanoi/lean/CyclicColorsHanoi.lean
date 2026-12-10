-- CyclicColorsHanoi.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09902

namespace CyclicColorsHanoi

def cyclicStep (xn xnm1 : Int) : Int := 2 * xn + 2 * xnm1

def cyclicD (xnp1 xn : Int) : Int := xnp1 + xn - 1

def hanoiStdStep (m : Int) : Int := 2 * m + 1

theorem cyclicStep_x0_0_x1_2 : cyclicStep 2 0 = 4 := rfl

theorem cyclicStep_n2 : cyclicStep 4 2 = 12 := rfl

theorem cyclicStep_n3 : cyclicStep 12 4 = 32 := rfl

theorem cyclicStep_n4 : cyclicStep 32 12 = 88 := rfl

theorem cyclicD_n1 : cyclicD 4 2 = 5 := rfl

theorem cyclicD_n2 : cyclicD 12 4 = 15 := rfl

theorem cyclicD_n3 : cyclicD 32 12 = 43 := rfl

theorem hanoiStdStep_1 : hanoiStdStep 1 = 3 := rfl

theorem hanoiStdStep_3 : hanoiStdStep 3 = 7 := rfl

theorem cyclicStep_even (xn xnm1 : Int) :
    cyclicStep xn xnm1 = 2 * (xn + xnm1) := by
  dsimp [cyclicStep]
  rw [Int.mul_add]

theorem cyclicStep_half_exact (xn xnm1 : Int) :
    cyclicStep xn xnm1 = (xn + xnm1) + (xn + xnm1) := by
  rw [cyclicStep_even]
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul]

theorem cyclicD_from_rec_0N2 (xn xnm1 : Int) :
    2 * cyclicD xn xnm1 + xn + 1 = cyclicD (cyclicStep xn xnm1) xn := by
  dsimp [cyclicD, cyclicStep]
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
  have h21 : (-2 : Int) + 1 = -1 := rfl
  have ha : 2 * xn + 2 * xnm1 + -2 + xn + 1 = 2 * xn + 2 * xnm1 + xn + (-2 + 1) := by ac_rfl
  rw [ha, h21]

theorem cyclicD_plus_half_eq_xnp1_sub1 (xn xnm1 : Int) :
    cyclicD xn xnm1 + (xn + xnm1) = cyclicStep xn xnm1 - 1 := by
  dsimp [cyclicD, cyclicStep]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have h2x : ∀ t : Int, t + t = 2 * t := fun t => by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul]
  have ha : xn + xnm1 + -1 + (xn + xnm1) = (xn + xn) + (xnm1 + xnm1) + -1 := by ac_rfl
  rw [ha, h2x xn, h2x xnm1]

theorem cyclicD_diff_xnp1 (xn xnm1 : Int) :
    cyclicD (cyclicStep xn xnm1) xn - cyclicD xn xnm1 = 2 * xn + xnm1 := by
  dsimp [cyclicD, cyclicStep]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : 2 * xn + 2 * xnm1 + xn + -1 + (-xn + -xnm1 + 1) =
      2 * xn + (2 * xnm1 + -xnm1) + (xn + -xn) + (1 + -1) := by ac_rfl
  have h2m : 2 * xnm1 + -xnm1 = xnm1 := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [ha, h2m, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem cyclicStep_monotone (xn1 xn2 xm1 xm2 : Int) (hn : xn1 <= xn2) (hm : xm1 <= xm2) :
    cyclicStep xn1 xm1 <= cyclicStep xn2 xm2 := by
  dsimp [cyclicStep]
  exact Int.add_le_add
    (Int.mul_le_mul_of_nonneg_left hn (by decide : (0 : Int) <= 2))
    (Int.mul_le_mul_of_nonneg_left hm (by decide : (0 : Int) <= 2))

theorem cyclicStep_nonneg (xn xnm1 : Int) (hn : 0 <= xn) (hm : 0 <= xnm1) :
    0 <= cyclicStep xn xnm1 := by
  dsimp [cyclicStep]
  exact Int.add_nonneg
    (Int.mul_nonneg (by decide : (0 : Int) <= 2) hn)
    (Int.mul_nonneg (by decide : (0 : Int) <= 2) hm)

theorem hanoiStdStep_pos (m : Int) (hm : 0 <= m) :
    0 < hanoiStdStep m := by
  dsimp [hanoiStdStep]
  have h2 := Int.mul_nonneg (by decide : (0 : Int) <= 2) hm
  have ha := Int.add_le_add_right h2 1
  rw [Int.zero_add] at ha
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) ha

theorem hanoiStdStep_strictMono (m1 m2 : Int) (h : m1 < m2) :
    hanoiStdStep m1 < hanoiStdStep m2 := by
  dsimp [hanoiStdStep]
  have hm : m1 + 1 <= m2 := h
  have h2 := Int.mul_le_mul_of_nonneg_left hm (by decide : (0 : Int) <= 2)
  rw [Int.mul_add, Int.mul_one] at h2
  have ha := Int.add_lt_add_left (by decide : (1 : Int) < 2) (2 * m1)
  have hb := Int.add_le_add_right h2 1
  exact Int.lt_of_lt_of_le ha (Int.le_trans h2 (by
    have hz := Int.add_le_add_left (by decide : (0 : Int) <= 1) (2 * m2)
    rw [Int.add_zero] at hz
    exact hz))

theorem cyclicD_monotone_xnp1 (x1 x2 xn : Int) (h : x1 <= x2) :
    cyclicD x1 xn <= cyclicD x2 xn := by
  dsimp [cyclicD]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_right h xn) (-1)

theorem cyclicSandwich_5_6_gap (xn : Int) :
    xn + 5 < xn + 6 :=
  Int.add_lt_add_left (by decide : (5 : Int) < 6) xn

end CyclicColorsHanoi
