namespace HadamardFreeMhdRotatingInstability

def mhdSectorQ (x y bmComp : Int) : Int := x * x + y * y + bmComp
def steadyPressureNum (oneMinusBSq rSq : Int) : Int := oneMinusBSq * (rSq - 1)
def forceResidual (b x : Int) : Int := (-x) + (1 - b * b) * x - (-(b * b) * x)
def sectorBmFactor (m betaOne betaTwo : Int) : Int := betaOne * (m * m) * betaTwo
def crossGradProdNum (y b m : Int) : Int := (y - b * m) * (y - b * m)

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

theorem thm01_force_balance_exact (b x : Int) :
    forceResidual b x = 0 := by
  dsimp [forceResidual]
  rw [Int.sub_mul, Int.one_mul, Int.neg_mul, Int.sub_eq_add_neg, Int.neg_neg]
  have s1 : x - b * b * x = x + -(b * b * x) := Int.sub_eq_add_neg
  rw [s1, ← Int.add_assoc (-x) x (-(b * b * x)), Int.add_left_neg, Int.zero_add, Int.add_left_neg]

theorem thm02_pressure_boundary_zero (oneMinusBSq : Int) :
    steadyPressureNum oneMinusBSq 1 = 0 := by
  dsimp [steadyPressureNum]
  exact Int.mul_zero oneMinusBSq

theorem thm03_pressure_interior_nonpos (hb : 0 ≤ oneMinusBSq) (hr : rSq ≤ 1) :
    steadyPressureNum oneMinusBSq rSq ≤ 0 := by
  dsimp [steadyPressureNum]
  have hn : rSq - 1 ≤ 0 := by
    have ha := Int.sub_le_sub_right hr 1
    rw [Int.sub_self] at ha
    exact ha
  have hm := Int.mul_le_mul_of_nonneg_left hn hb
  rw [Int.mul_zero] at hm
  exact hm

theorem thm04_pressure_interior_strict_neg (hb : 0 < oneMinusBSq) (hr : rSq < 1) :
    steadyPressureNum oneMinusBSq rSq < 0 := by
  dsimp [steadyPressureNum]
  have hn : 0 < 1 - rSq := Int.sub_pos.mpr hr
  have hp := Int.mul_pos hb hn
  have hneg := Int.neg_lt_neg hp
  have hflip : -(1 - rSq) = rSq - 1 := by
    have s1 : 1 - rSq = 1 + -rSq := Int.sub_eq_add_neg
    have s2 : rSq - 1 = rSq + -(1 : Int) := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm (-1) rSq]
  rw [Int.neg_zero, ← Int.mul_neg, hflip] at hneg
  exact hneg

theorem thm05_subalfvenic_coeff_pos (b : Int) (hb : b * b < 1) :
    0 < 1 - b * b :=
  Int.sub_pos.mpr hb

theorem thm06_superalfvenic_coeff_neg (b : Int) (hb : 1 < b * b) :
    1 - b * b < 0 := by
  have hp : 0 < b * b - 1 := Int.sub_pos.mpr hb
  have hn := Int.neg_lt_neg hp
  rw [Int.neg_zero] at hn
  have s1 : b * b - 1 = b * b + -(1 : Int) := Int.sub_eq_add_neg
  have s2 : 1 - b * b = 1 + -(b * b) := Int.sub_eq_add_neg
  rw [s1, Int.neg_add, Int.neg_neg, Int.add_comm (-(b * b)) 1, ← s2] at hn
  exact hn

theorem thm07_sector_bm_nonneg (m : Int) (h1 : 0 ≤ betaOne) (h2 : 0 ≤ betaTwo) :
    0 ≤ sectorBmFactor m betaOne betaTwo := by
  dsimp [sectorBmFactor]
  exact Int.mul_nonneg (Int.mul_nonneg h1 (sq_nonneg m)) h2

theorem thm08_sector_q_nonneg (x y bmComp : Int) (hb : 0 ≤ bmComp) :
    0 ≤ mhdSectorQ x y bmComp := by
  dsimp [mhdSectorQ]
  exact Int.add_nonneg (Int.add_nonneg (sq_nonneg x) (sq_nonneg y)) hb

theorem thm09_sector_q_strict_pos (hx : x ≠ 0) (y bmComp : Int) (hb : 0 ≤ bmComp) :
    0 < mhdSectorQ x y bmComp := by
  dsimp [mhdSectorQ]
  have hsq : 0 < x * x := by
    cases Int.lt_trichotomy x 0 with
    | inl hn =>
      have hp : 0 < -x := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hrest =>
      cases hrest with
      | inl hz => exact False.elim (hx hz)
      | inr hp => exact Int.mul_pos hp hp
  have hr : 0 ≤ y * y + bmComp := Int.add_nonneg (sq_nonneg y) hb
  have ha := Int.add_le_add_left hr (x * x)
  rw [Int.add_zero] at ha
  rw [Int.add_assoc]
  exact Int.lt_of_lt_of_le hsq ha

theorem thm10_hadamard_ret_num_pos (x q : Int) (hx : 0 < x) (hq : 0 < q) :
    0 < 4 * x * q :=
  Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 4) hx) hq

theorem thm11_hadamard_ret_num_zero_on_axis (q : Int) :
    4 * 0 * q = 0 := by
  rw [Int.mul_zero, Int.zero_mul]

theorem thm12_hadamard_beta_complement (beta denom : Int) (h : beta ≤ denom) :
    0 ≤ denom - beta :=
  Int.sub_nonneg.mpr h

theorem thm13_cross_grad_prod_nonneg (y b m : Int) :
    0 ≤ crossGradProdNum y b m := by
  dsimp [crossGradProdNum]
  exact sq_nonneg (y - b * m)

theorem thm14_pressure_origin_min (_hb : 0 ≤ oneMinusBSq) :
    steadyPressureNum oneMinusBSq 0 = -oneMinusBSq := by
  dsimp [steadyPressureNum]
  rw [Int.mul_neg, Int.mul_one]

theorem thm15_pressure_monotone_in_rSq (hb : 0 ≤ oneMinusBSq) (hr : r1 ≤ r2) :
    steadyPressureNum oneMinusBSq r1 ≤ steadyPressureNum oneMinusBSq r2 := by
  dsimp [steadyPressureNum]
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hr 1) hb

theorem thm16_centripetal_curl_free_component (x1 x2 : Int) :
    (-x2) * 0 + x1 * 0 = 0 := by
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem thm17_magnetic_scale_pressure_drop (b1 b2 rSq : Int) (hr : rSq ≤ 1) (hb : b1 * b1 ≤ b2 * b2) :
    steadyPressureNum (1 - b1 * b1) rSq ≤ steadyPressureNum (1 - b2 * b2) rSq := by
  dsimp [steadyPressureNum]
  have hn : rSq - 1 ≤ 0 := by
    have ha := Int.sub_le_sub_right hr 1
    rw [Int.sub_self] at ha
    exact ha
  have hn0 : 0 ≤ 1 - rSq := by
    have hs := Int.neg_le_neg hn
    rw [Int.neg_zero] at hs
    have s1 : rSq - 1 = rSq + -1 := Int.sub_eq_add_neg
    have s2 : 1 - rSq = 1 + -rSq := Int.sub_eq_add_neg
    rw [s1, Int.neg_add, Int.neg_neg, Int.add_comm (-rSq) 1, ← s2] at hs
    exact hs
  have hdiff : 1 - b2 * b2 ≤ 1 - b1 * b1 := Int.sub_le_sub_left hb 1
  have hm := Int.mul_le_mul_of_nonneg_right hdiff hn0
  have hneg := Int.neg_le_neg hm
  have hflip : -(1 - rSq) = rSq - 1 := by
    have s1 : 1 - rSq = 1 + -rSq := Int.sub_eq_add_neg
    have s2 : rSq - 1 = rSq + -(1 : Int) := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm (-1) rSq]
  rw [← Int.mul_neg, ← Int.mul_neg, hflip] at hneg
  exact hneg

theorem thm18_rotating_eq_even_in_b (b rSq : Int) :
    steadyPressureNum (1 - (-b) * (-b)) rSq = steadyPressureNum (1 - b * b) rSq := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem thm19_mhd_sector_q_monotone_bm (x y bm1 bm2 : Int) (h : bm1 ≤ bm2) :
    mhdSectorQ x y bm1 ≤ mhdSectorQ x y bm2 := by
  dsimp [mhdSectorQ]
  exact Int.add_le_add_left h (x * x + y * y)

theorem thm20_hadamard_ret_odd_in_x (x y bmComp : Int) :
    (-x) * mhdSectorQ (-x) y bmComp = -(x * mhdSectorQ x y bmComp) := by
  dsimp [mhdSectorQ]
  have hx : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hx, Int.neg_mul]

end HadamardFreeMhdRotatingInstability
