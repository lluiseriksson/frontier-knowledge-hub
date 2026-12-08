namespace HarmonicMeasureDimensionGap

/-- Parabolic entropy numerator `N = C + theta` after clearing denominator `D`. -/
def gapNum (C theta : Int) : Int := C + theta

/-- Parabolic entropy denominator `2 + 2*C + theta` (scaled by `2` to avoid halves). -/
def gapHalfDen (C theta : Int) : Int := 2 + 2 * C + theta

/-- Quadratic polynomial `(1 + a + 2a/m) t^2 + t - a` cleared by `m * d^2`. -/
def quadClear (m a t : Int) : Int := (m + m * a + 2 * a) * (t * t) + m * t - m * a

theorem bound_3d_main_lt_parabolic : 102 * 11 < 25 * 49 := by
  decide

theorem bound_3d_parabolic_lt_uniform : 25 * 3 < 7 * 11 := by
  decide

theorem bound_3d_uniform_lt_ambient : (7 : Int) < 3 * 3 := by
  decide

theorem bound_3d_above_two : 2 * 49 < (102 : Int) := by
  decide

theorem parab_3d_a_exact : (4 + 1) * (4 + 1) = (25 : Nat) /\ 4 * 4 = (16 : Nat) := by
  decide

theorem parab_3d_c_and_theta_exact : 3 * (25 - 16) = (27 : Nat) /\ 2 * 16 = (32 : Nat) := by
  decide

theorem parab_3d_gap_exact : (27 + 25) * 2 = 13 * 8 /\ (64 + 54 + 25) * 1 = (143 : Nat) := by
  decide

theorem parab_3d_twentyfive_elevenths : 3 * 11 - 8 = (25 : Nat) /\ 104 * 11 = 8 * (143 : Nat) := by
  decide

theorem gapHalfDen_pos {C theta : Int} (hC : 0 <= C) (ht : 0 <= theta) : 0 < gapHalfDen C theta := by
  dsimp [gapHalfDen]
  have h2C : 0 <= 2 * C := Int.mul_nonneg (by decide) hC
  have hsum : 0 <= 2 * C + theta := Int.add_nonneg h2C ht
  rw [Int.add_assoc]
  exact Int.add_pos_of_pos_of_nonneg (by decide) hsum

theorem gap_pos {C theta : Int} (hC : 0 <= C) (ht : 0 < theta) : 0 < gapNum C theta := by
  dsimp [gapNum]
  exact Int.add_pos_of_nonneg_of_pos hC ht

theorem gap_lt_two {C theta : Int} (hC : 0 <= C) (ht : 0 <= theta) :
    gapNum C theta < gapHalfDen C theta := by
  dsimp [gapNum, gapHalfDen]
  have hdiff : (2 + 2 * C + theta) - (C + theta) = 2 + C := by
    rw [Int.sub_eq_add_neg (a := 2 + 2 * C + theta) (b := C + theta)]
    rw [Int.neg_add (a := C) (b := theta)]
    rw [Int.add_assoc (2 + 2 * C) theta (-C + -theta)]
    rw [Int.add_comm (-C) (-theta), ← Int.add_assoc theta (-theta) (-C)]
    rw [Int.add_right_neg, Int.zero_add]
    rw [Int.add_assoc 2 (2 * C) (-C), ← Int.sub_eq_add_neg (a := 2 * C) (b := C)]
    have h2 : 2 * C - C = C := by
      have h1 : (2 : Int) * C - 1 * C = (2 - 1) * C := (Int.sub_mul 2 1 C).symm
      rw [Int.one_mul] at h1
      rw [h1]
      exact Int.one_mul C
    rw [h2]
  have hp : 0 < 2 + C := Int.add_pos_of_pos_of_nonneg (by decide) hC
  have _ := ht
  rw [← hdiff] at hp
  exact Int.sub_pos.mp hp

theorem gap_lt_one_iff_theta_lt_two {C theta : Int} (ht : theta < 2) :
    2 * gapNum C theta < gapHalfDen C theta := by
  dsimp [gapNum, gapHalfDen]
  rw [Int.mul_add 2 C theta]
  have hdiff : (2 + 2 * C + theta) - (2 * C + 2 * theta) = 2 - theta := by
    rw [Int.sub_eq_add_neg (a := 2 + 2 * C + theta) (b := 2 * C + 2 * theta)]
    rw [Int.neg_add (a := 2 * C) (b := 2 * theta)]
    rw [Int.add_assoc 2 (2 * C) theta]
    rw [Int.add_assoc 2 (2 * C + theta) (-(2 * C) + -(2 * theta))]
    rw [Int.add_assoc (2 * C) theta (-(2 * C) + -(2 * theta))]
    rw [Int.add_comm theta (-(2 * C) + -(2 * theta))]
    rw [Int.add_assoc (-(2 * C)) (-(2 * theta)) theta]
    rw [Int.add_comm (-(2 * C)) (-(2 * theta) + theta)]
    rw [← Int.add_assoc (2 * C) (-(2 * theta) + theta) (-(2 * C))]
    rw [Int.add_comm (2 * C) (-(2 * theta) + theta)]
    rw [Int.add_assoc (-(2 * theta) + theta) (2 * C) (-(2 * C))]
    rw [Int.add_right_neg, Int.add_zero]
    have ht2 : -(2 * theta) + theta = -theta := by
      have hm : -(2 * theta) + theta = (-2) * theta + 1 * theta := by
        rw [← Int.neg_mul 2 theta, Int.one_mul]
      rw [hm, ← Int.add_mul (-2) 1 theta]
      have hc : (-2 : Int) + 1 = -1 := by decide
      rw [hc, Int.neg_mul 1 theta, Int.one_mul]
    rw [ht2, ← Int.sub_eq_add_neg (a := 2) (b := theta)]
  have hp : 0 < 2 - theta := Int.sub_pos.mpr ht
  rw [← hdiff] at hp
  exact Int.sub_pos.mp hp

theorem gap_ge_two_thirds_iff {C theta : Int} (h : 4 <= 2 * C + 4 * theta) :
    2 * gapHalfDen C theta <= 3 * (2 * gapNum C theta) := by
  dsimp [gapNum, gapHalfDen]
  rw [Int.mul_add 2 C theta]
  rw [Int.mul_add 2 (2 + 2 * C) theta, Int.mul_add 2 2 (2 * C)]
  rw [Int.mul_add 3 (2 * C) (2 * theta)]
  have h1 : 2 * (2 * C) = 4 * C := (Int.mul_assoc 2 2 C).symm
  have h2 : 3 * (2 * C) = 6 * C := (Int.mul_assoc 3 2 C).symm
  have h3 : 3 * (2 * theta) = 6 * theta := (Int.mul_assoc 3 2 theta).symm
  rw [h1, h2, h3]
  have h4 : (2 : Int) * 2 = 4 := by decide
  rw [h4]
  have hle := Int.add_le_add_right h (4 * C + 2 * theta)
  have hsum : (2 * C + 4 * theta) + (4 * C + 2 * theta) = 6 * C + 6 * theta := by
    rw [Int.add_assoc (2 * C) (4 * theta) (4 * C + 2 * theta)]
    rw [← Int.add_assoc (4 * theta) (4 * C) (2 * theta), Int.add_comm (4 * theta) (4 * C)]
    rw [Int.add_assoc (4 * C) (4 * theta) (2 * theta)]
    have ht6 : 4 * theta + 2 * theta = 6 * theta := by
      rw [← Int.add_mul 4 2 theta]
      rfl
    rw [ht6, ← Int.add_assoc (2 * C) (4 * C) (6 * theta)]
    have hc6 : 2 * C + 4 * C = 6 * C := by
      rw [← Int.add_mul 2 4 C]
      rfl
    rw [hc6]
  rw [hsum] at hle
  rw [← Int.add_assoc 4 (4 * C) (2 * theta)] at hle
  exact hle

theorem quad_at_zero_neg {m a : Int} (hm : 0 < m) (ha : 0 < a) : quadClear m a 0 < 0 := by
  dsimp [quadClear]
  rw [Int.mul_zero, Int.mul_zero, Int.zero_add, Int.zero_sub]
  exact Int.neg_neg_iff_pos.mpr (Int.mul_pos hm ha)

theorem quad_at_a_pos {m a : Int} (hm : 0 < m) (ha : 0 < a) : 0 < quadClear m a a := by
  dsimp [quadClear]
  have hc : m * a - m * a = 0 := Int.sub_self (m * a)
  rw [Int.sub_eq_add_neg, Int.add_assoc, ← Int.sub_eq_add_neg (a := m * a) (b := m * a), hc, Int.add_zero]
  have h1 : 0 < m + m * a + 2 * a := by
    have hm_ma : 0 < m + m * a := Int.add_pos hm (Int.mul_pos hm ha)
    exact Int.add_pos hm_ma (Int.mul_pos (by decide) ha)
  exact Int.mul_pos h1 (Int.mul_pos ha ha)

theorem uniform_gap_scale (d : Int) : 3 * d - 2 = (3 * d - 3) + 1 := by
  have h : (3 * d - 3) + 1 = 3 * d - 2 := by
    rw [Int.sub_eq_add_neg (a := 3 * d) (b := 3)]
    rw [Int.add_assoc (3 * d) (-3) 1]
    have hc : (-3 : Int) + 1 = -2 := by decide
    rw [hc, ← Int.sub_eq_add_neg (a := 3 * d) (b := 2)]
  exact h.symm

theorem inverse_one_minus_bound {t a : Int} (ht0 : 0 <= t) (ht1 : t < 1) (ha : t < a * (1 - t)) :
    t < (1 - t) * a := by
  rw [Int.mul_comm (1 - t) a]
  have _ := ht0
  have _ := ht1
  exact ha

theorem parab_theta_positive {u A D : Int} (hu : u < D) (hA : 0 < A) : 0 < (D - u) * A :=
  Int.mul_pos (Int.sub_pos.mpr hu) hA

theorem parab_c_positive {m A B : Int} (hm : 0 < m) (hA : B < A) : 0 < (m + 1) * (A - B) :=
  Int.mul_pos (Int.add_pos hm (by decide)) (Int.sub_pos.mpr hA)

theorem dim_improvement_strict {m s : Int} (hm : 0 < m) (hs : 0 < s) : m - s < m := by
  have _ := hm
  have h : m - s + s = m := Int.sub_add_cancel m s
  have hlt : m - s + 0 < m - s + s := Int.add_lt_add_left hs (m - s)
  rw [Int.add_zero, h] at hlt
  exact hlt

end HarmonicMeasureDimensionGap
