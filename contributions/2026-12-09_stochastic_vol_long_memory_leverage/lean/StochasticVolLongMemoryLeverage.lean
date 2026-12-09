namespace StochasticVolLongMemoryLeverage

def covDetNum (sig rhoDen rhoNum : Int) : Int :=
  (sig * sig) * (rhoDen * rhoDen - rhoNum * rhoNum)
def stationarityGap (phiDen phiNum : Int) : Int := phiDen * phiDen - phiNum * phiNum
def longMemExpNum (dDen dNum : Int) : Int := 2 * dNum - dDen
def volStep (mu phi hPrev eta : Int) : Int := mu + phi * (hPrev - mu) + eta
def cholVarSum (rho ortho sig : Int) : Int :=
  (rho * sig) * (rho * sig) + (ortho * sig) * (ortho * sig)

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

private theorem two_mul_eq (a : Int) : 2 * a = a + a := by
  have h : (2 : Int) = 1 + 1 := by decide
  rw [h, Int.add_mul, Int.one_mul]

theorem thm01_chol_var_conservation (rho ortho sig : Int) (hunit : rho * rho + ortho * ortho = 1) :
    cholVarSum rho ortho sig = sig * sig := by
  dsimp [cholVarSum]
  have f1 : ∀ u v : Int, (u * v) * (u * v) = (u * u) * (v * v) := by
    intro u v
    rw [Int.mul_assoc u v (u * v), ← Int.mul_assoc v u v, Int.mul_comm v u,
        Int.mul_assoc u v v, ← Int.mul_assoc u u (v * v)]
  rw [f1 rho sig, f1 ortho sig, ← Int.add_mul, hunit, Int.one_mul]

theorem thm02_cov_det_nonneg (sig : Int) (hr : rhoNum * rhoNum ≤ rhoDen * rhoDen) :
    0 ≤ covDetNum sig rhoDen rhoNum := by
  dsimp [covDetNum]
  exact Int.mul_nonneg (sq_nonneg sig) (Int.sub_nonneg.mpr hr)

theorem thm03_cov_det_pos (hsig : sig ≠ 0) (hr : rhoNum * rhoNum < rhoDen * rhoDen) :
    0 < covDetNum sig rhoDen rhoNum := by
  dsimp [covDetNum]
  have hs : 0 < sig * sig := by
    cases Int.lt_trichotomy sig 0 with
    | inl hn =>
      have hp : 0 < -sig := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hr0 =>
      cases hr0 with
      | inl hz => exact False.elim (hsig hz)
      | inr hp => exact Int.mul_pos hp hp
  exact Int.mul_pos hs (Int.sub_pos.mpr hr)

theorem thm04_cov_det_pythagorean (rho ortho den : Int)
    (h : rho * rho + ortho * ortho = den * den) :
    den * den - rho * rho = ortho * ortho := by
  rw [← h, Int.add_comm (rho * rho) (ortho * ortho)]
  have s1 : ortho * ortho + rho * rho - rho * rho = ortho * ortho + rho * rho + -(rho * rho) := Int.sub_eq_add_neg
  rw [s1, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem thm05_stationarity_gap_pos (h : phiNum * phiNum < phiDen * phiDen) :
    0 < stationarityGap phiDen phiNum := by
  dsimp [stationarityGap]
  exact Int.sub_pos.mpr h

theorem thm06_stationarity_gap_factor (a b : Int) :
    stationarityGap a b = (a - b) * (a + b) := by
  dsimp [stationarityGap]
  rw [Int.sub_mul, Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
  have s1 : (a * a + a * b) - (a * b + b * b) = (a * a + a * b) + -(a * b + b * b) := Int.sub_eq_add_neg
  have s2 : a * a - b * b = a * a + -(b * b) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.add_assoc (a * a) (a * b) (-(a * b) + -(b * b)),
      ← Int.add_assoc (a * b) (-(a * b)) (-(b * b)), Int.add_right_neg, Int.zero_add]

theorem thm07_stationarity_even_phi (a b : Int) :
    stationarityGap a (-b) = stationarityGap a b := by
  dsimp [stationarityGap]
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem thm08_long_mem_exp_lower (hd : 0 < dNum) (dDen : Int) :
    -dDen < longMemExpNum dDen dNum := by
  dsimp [longMemExpNum]
  have ha := Int.add_lt_add_right (Int.mul_pos (by decide : (0 : Int) < 2) hd) (-dDen)
  have s1 : 2 * dNum - dDen = 2 * dNum + -dDen := Int.sub_eq_add_neg
  rw [Int.zero_add] at ha
  rw [s1]
  exact ha

theorem thm09_long_mem_exp_upper (hd : 2 * dNum < dDen) :
    longMemExpNum dDen dNum < 0 := by
  dsimp [longMemExpNum]
  have hp : 0 < dDen - 2 * dNum := Int.sub_pos.mpr hd
  have hn := Int.neg_lt_neg hp
  rw [Int.neg_zero] at hn
  have s1 : dDen - 2 * dNum = dDen + -(2 * dNum) := Int.sub_eq_add_neg
  have s2 : 2 * dNum - dDen = 2 * dNum + -dDen := Int.sub_eq_add_neg
  rw [s1, Int.neg_add, Int.neg_neg, Int.add_comm (-dDen) (2 * dNum), ← s2] at hn
  exact hn

theorem thm10_vol_step_at_mean (mu phi : Int) :
    volStep mu phi mu 0 = mu := by
  dsimp [volStep]
  rw [Int.sub_self, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem thm11_vol_step_innovation_shift (mu phi hPrev eta1 eta2 : Int) :
    volStep mu phi hPrev (eta1 + eta2) = volStep mu phi hPrev eta1 + eta2 := by
  dsimp [volStep]
  rw [← Int.add_assoc]

theorem thm12_vol_step_monotone_in_h (mu phi h1 h2 eta : Int)
    (hp : 0 ≤ phi) (hh : h1 ≤ h2) :
    volStep mu phi h1 eta ≤ volStep mu phi h2 eta := by
  dsimp [volStep]
  exact Int.add_le_add_right
    (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hh mu) hp) mu) eta

theorem thm13_zero_leverage_orthogonal (sig rhoDen : Int) :
    covDetNum sig rhoDen 0 = (sig * sig) * (rhoDen * rhoDen) := by
  dsimp [covDetNum]
  rw [Int.sub_zero]

theorem thm14_perfect_leverage_singular (sig rho : Int) :
    covDetNum sig rho rho = 0 := by
  dsimp [covDetNum]
  rw [Int.sub_self, Int.mul_zero]

theorem thm15_leverage_even_in_rho (sig rhoDen rhoNum : Int) :
    covDetNum sig rhoDen (-rhoNum) = covDetNum sig rhoDen rhoNum := by
  dsimp [covDetNum]
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem thm16_long_mem_midpoint_exp (dDen : Int) :
    longMemExpNum (4 * dDen) dDen = -(2 * dDen) := by
  dsimp [longMemExpNum]
  have h1 : 4 * dDen = 2 * dDen + 2 * dDen := by
    have ht : (4 : Int) = 2 + 2 := by decide
    rw [ht, Int.add_mul]
  have s1 : 2 * dDen - 4 * dDen = 2 * dDen + -(4 * dDen) := Int.sub_eq_add_neg
  rw [s1, h1, Int.neg_add, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

theorem thm17_stationarity_monotone_bound (a b1 b2 : Int) (hb : b1 * b1 ≤ b2 * b2) :
    stationarityGap a b2 ≤ stationarityGap a b1 := by
  dsimp [stationarityGap]
  exact Int.sub_le_sub_left hb (a * a)

theorem thm18_chol_var_monotone_sig (rho ortho s1 s2 : Int) (hs : s1 * s1 ≤ s2 * s2)
    (h1 : rho * rho + ortho * ortho = 1) :
    cholVarSum rho ortho s1 ≤ cholVarSum rho ortho s2 := by
  rw [thm01_chol_var_conservation rho ortho s1 h1, thm01_chol_var_conservation rho ortho s2 h1]
  exact hs

theorem thm19_chol_var_even_sig (rho ortho sig : Int) :
    cholVarSum rho ortho (-sig) = cholVarSum rho ortho sig := by
  dsimp [cholVarSum]
  have h1 : (rho * -sig) * (rho * -sig) = (rho * sig) * (rho * sig) := by
    rw [Int.mul_neg, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  have h2 : (ortho * -sig) * (ortho * -sig) = (ortho * sig) * (ortho * sig) := by
    rw [Int.mul_neg, Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [h1, h2]

theorem thm20_long_mem_monotone_d (dDen d1 d2 : Int) (hd : d1 ≤ d2) :
    longMemExpNum dDen d1 ≤ longMemExpNum dDen d2 := by
  dsimp [longMemExpNum]
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hd (by decide : (0 : Int) ≤ 2)) dDen

end StochasticVolLongMemoryLeverage
