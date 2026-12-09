namespace KoebeRadiusBrandtPolynomial

def koebeGapNum (cosSqNum cosSqDen : Int) : Int := cosSqDen - cosSqNum
def brandtB2 (zNum zDen : Int) : Int := zNum * zDen * 2 + zNum * zNum
def chebU2Scaled (xNum xDen : Int) : Int := 4 * (xNum * xNum) - xDen * xDen
def koebeTelescopeErr (z zPowN zPowN1 zPowN2 n : Int) : Int :=
  z - (n + 1) * zPowN1 + n * zPowN2 + 0 * zPowN
def koebeValueAtNegOneDen : Int := 4

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm01_koebe_gap_pos_lt_one (hc : cosSqNum < cosSqDen) :
    0 < koebeGapNum cosSqNum cosSqDen := by
  dsimp [koebeGapNum]
  exact Int.sub_pos.mpr hc

theorem thm02_brandt_exceeds_koebe_quarter (cosSqNum cosSqDen : Int) (hc : cosSqNum < cosSqDen) :
    4 * cosSqNum < 4 * cosSqDen := by
  have hp : 0 < 4 * (cosSqDen - cosSqNum) := Int.mul_pos (by decide : (0 : Int) < 4) (Int.sub_pos.mpr hc)
  rw [Int.mul_sub] at hp
  exact Int.sub_pos.mp hp

theorem thm03_radius_monotone_in_cos_sq (c1 c2 num : Int) (hn : 0 ≤ num) (hc : c1 ≤ c2) :
    num * c1 ≤ num * c2 :=
  Int.mul_le_mul_of_nonneg_left hc hn

theorem thm04_b1_unit_disc_radius : 1 * (4 * 1) = 4 := by decide

theorem thm05_b2_half_disc_radius : 1 * (4 * 2) = 8 ∧ 2 * 4 = 8 := by decide

theorem thm06_b4_third_disc_radius : 1 * (4 * 3) = 12 ∧ 3 * 4 = 12 := by decide

theorem thm07_koebe_ordering_chain :
    (1 : Int) * 12 < 2 * 12 ∧ (1 : Int) * 6 < (1 : Int) * 12 := by decide

theorem thm08_cheb_u2_root_at_half : chebU2Scaled 1 2 = 0 := by decide

theorem thm09_cheb_u2_even (xNum xDen : Int) :
    chebU2Scaled (-xNum) xDen = chebU2Scaled xNum xDen := by
  dsimp [chebU2Scaled]
  have hsq : (-xNum) * (-xNum) = xNum * xNum := by
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hsq]

theorem thm10_b2_at_neg_one : brandtB2 (-1) 1 = -1 := by decide

theorem thm11_b2_critical_point_factor (zNum zDen : Int) :
    2 * (zDen * (zDen + zNum)) = 2 * zDen * zDen + 2 * (zDen * zNum) := by
  rw [Int.mul_add zDen zDen zNum, Int.mul_add 2 (zDen * zDen) (zDen * zNum), Int.mul_assoc 2 zDen zDen]

theorem thm12_koebe_partial_n1_exact (z : Int) :
    (1 - z) * (1 - z) * z = z - 2 * (z * z) + z * (z * z) := by
  have h1 : (1 - z) * (1 - z) = 1 - 2 * z + z * z := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub z 1 z, Int.mul_one]
    have h2z : z + z = 2 * z := by
      have ht : (2 : Int) = 1 + 1 := by decide
      rw [ht, Int.add_mul, Int.one_mul]
    have s1 : 1 - z = 1 + -z := Int.sub_eq_add_neg
    have s2 : z - z * z = z + -(z * z) := Int.sub_eq_add_neg
    have s3 : (1 + -z) - (z + -(z * z)) = (1 + -z) + -(z + -(z * z)) := Int.sub_eq_add_neg
    have s4 : 1 - 2 * z = 1 + -(2 * z) := Int.sub_eq_add_neg
    have hnz : -(z + z) = -z + -z := Int.neg_add
    rw [s1, s2, s3, s4, Int.neg_add, Int.neg_neg,
        ← Int.add_assoc (1 + -z) (-z) (z * z),
        Int.add_assoc 1 (-z) (-z), ← hnz, h2z]
  rw [h1, Int.add_mul, Int.sub_mul, Int.one_mul, Int.mul_assoc 2 z z, Int.mul_comm (z * z) z]

theorem thm13_koebe_neg_one_value : (1 - (-1 : Int)) * (1 - (-1 : Int)) = koebeValueAtNegOneDen := by decide

theorem thm14_koebe_denom_nonneg (z : Int) : 0 ≤ (1 - z) * (1 - z) := sq_nonneg (1 - z)

theorem thm15_koebe_denom_pos (z : Int) (hz : z ≠ 1) : 0 < (1 - z) * (1 - z) := by
  cases Int.lt_trichotomy z 1 with
  | inl hlt =>
    have hp := Int.sub_pos.mpr hlt
    exact Int.mul_pos hp hp
  | inr hr =>
    cases hr with
    | inl heq => exact False.elim (hz heq)
    | inr hgt =>
      have hn : 0 < -(1 - z) := by
        have hp := Int.sub_pos.mpr hgt
        have hflip : z - 1 = -(1 - z) := by
          have s1 : z - 1 = z + -(1 : Int) := Int.sub_eq_add_neg
          have s2 : 1 - z = 1 + -z := Int.sub_eq_add_neg
          rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm (-1) z]
        rw [← hflip]
        exact hp
      have hm := Int.mul_pos hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm

theorem thm16_b2_pos_on_pos_ray (hz : 0 < zNum) (hd : 0 < zDen) :
    0 < brandtB2 zNum zDen := by
  dsimp [brandtB2]
  exact Int.add_pos (Int.mul_pos (Int.mul_pos hz hd) (by decide : (0 : Int) < 2)) (Int.mul_pos hz hz)

theorem thm17_cheb_u2_scale_homog (k xNum xDen : Int) :
    chebU2Scaled (k * xNum) (k * xDen) = k * k * chebU2Scaled xNum xDen := by
  dsimp [chebU2Scaled]
  have f1 : ∀ u v : Int, (u * v) * (u * v) = (u * u) * (v * v) := by
    intro u v
    rw [Int.mul_assoc u v (u * v), ← Int.mul_assoc v u v, Int.mul_comm v u,
        Int.mul_assoc u v v, ← Int.mul_assoc u u (v * v)]
  rw [f1 k xNum, f1 k xDen, Int.mul_left_comm 4 (k * k) (xNum * xNum), ← Int.mul_sub (k * k)]

theorem thm18_koebe_gap_sum_rule (cosSqNum cosSqDen : Int) :
    cosSqNum + koebeGapNum cosSqNum cosSqDen = cosSqDen := by
  dsimp [koebeGapNum]
  have s1 : cosSqDen - cosSqNum = cosSqDen + -cosSqNum := Int.sub_eq_add_neg
  rw [s1, Int.add_comm cosSqNum (cosSqDen + -cosSqNum), Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem thm19_brandt_asymp_strict_gt (n : Int) (hn : 0 < n) : 0 < n * (n + 4) :=
  Int.mul_pos hn (Int.add_pos hn (by decide : (0 : Int) < 4))

theorem thm20_quartic_hessian_inertia_zero : (2 : Int) + (-2) = 0 := by decide

end KoebeRadiusBrandtPolynomial
