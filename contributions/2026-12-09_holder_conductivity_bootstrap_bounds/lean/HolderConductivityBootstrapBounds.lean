namespace HolderConductivityBootstrapBounds

def regGainNum (aNum aDen : Int) : Int := 4 * aNum - 3 * aDen
def dyadicSpanNum (aNum aDen : Int) : Int := 2 * aDen - 2 * aNum
def bootPolyNum (x : Int) : Int := 17 * (x * x) - 74 * x + 49
def alessGapScaled (kappa gamma g : Int) : Int := (kappa - gamma) * (kappa - gamma) * g
def condContrast (kappa gamma : Int) : Int := kappa - gamma

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm01_sqrt134_lower_bracket : (23 : Int) * 23 < 4 * 134 := by decide

theorem thm02_sqrt134_upper_bracket : (4 : Int) * 134 < 24 * 24 := by decide

theorem thm03_lower_bracket_gt_three_quarters : (3 : Int) * 17 < 4 * 13 := by decide

theorem thm04_upper_bracket_lt_one : (14 : Int) < 17 := by decide

theorem thm05_boot_poly_sign_at_brackets :
    (17 * 13 * 13 - 74 * 13 * 17 + 49 * 17 * 17 : Int) > 0 ∧
    (17 * 14 * 14 - 74 * 14 * 17 + 49 * 17 * 17 : Int) < 0 := by decide

theorem thm06_boot_poly_at_one : bootPolyNum 1 = -8 := by decide

theorem thm07_reg_gain_pos_above_three_quarters (aNum aDen : Int)
    (h : 3 * aDen < 4 * aNum) :
    0 < regGainNum aNum aDen := by
  dsimp [regGainNum]
  exact Int.sub_pos.mpr h

theorem thm08_reg_gain_zero_at_three_quarters (k : Int) :
    regGainNum (3 * k) (4 * k) = 0 := by
  dsimp [regGainNum]
  rw [← Int.mul_assoc 4 3 k, ← Int.mul_assoc 3 4 k]
  have h43 : (4 : Int) * 3 = 3 * 4 := by decide
  rw [h43, Int.sub_self]

theorem thm09_reg_gain_at_one (a : Int) :
    regGainNum a a = a := by
  dsimp [regGainNum]
  have h43 : 4 * a - 3 * a = (4 - 3) * a := (Int.sub_mul 4 3 a).symm
  have h1 : (4 : Int) - 3 = 1 := by decide
  rw [h43, h1, Int.one_mul]

theorem thm10_reg_gain_monotone (a1 a2 aDen : Int) (h : a1 ≤ a2) :
    regGainNum a1 aDen ≤ regGainNum a2 aDen := by
  dsimp [regGainNum]
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 4)) (3 * aDen)

theorem thm11_dyadic_span_pos_lt_one (aNum aDen : Int) (ha : aNum < aDen) :
    0 < dyadicSpanNum aNum aDen := by
  dsimp [dyadicSpanNum]
  rw [← Int.mul_sub]
  exact Int.mul_pos (by decide : (0 : Int) < 2) (Int.sub_pos.mpr ha)

theorem thm12_dyadic_span_zero_at_one (a : Int) :
    dyadicSpanNum a a = 0 := by
  dsimp [dyadicSpanNum]
  exact Int.sub_self (2 * a)

theorem thm13_aless_gap_nonneg (kappa gamma g : Int) (hg : 0 ≤ g) :
    0 ≤ alessGapScaled kappa gamma g := by
  dsimp [alessGapScaled]
  exact Int.mul_nonneg (sq_nonneg (kappa - gamma)) hg

theorem thm14_aless_upper_ge_lower (gamma kappa u : Int)
    (hg0 : 0 ≤ gamma) (hgk : gamma ≤ kappa) (hk : 0 < kappa) (hu : 0 ≤ u) :
    gamma * ((kappa - gamma) * u) ≤ kappa * ((kappa - gamma) * u) :=
  let _ := hg0
  let _ := hk
  Int.mul_le_mul_of_nonneg_right hgk (Int.mul_nonneg (Int.sub_nonneg.mpr hgk) hu)

theorem thm15_aless_exact_gap_identity (kappa gamma u : Int) :
    kappa * ((kappa - gamma) * u) - gamma * ((kappa - gamma) * u) =
      alessGapScaled kappa gamma u := by
  dsimp [alessGapScaled]
  rw [← Int.sub_mul kappa gamma ((kappa - gamma) * u), Int.mul_assoc (kappa - gamma) (kappa - gamma) u]

theorem thm16_cond_contrast_nonneg (gamma kappa : Int) (h : gamma ≤ kappa) :
    0 ≤ condContrast kappa gamma :=
  Int.sub_nonneg.mpr h

theorem thm17_cond_contrast_strict_pos (gamma kappa : Int) (h : gamma < kappa) :
    0 < condContrast kappa gamma :=
  Int.sub_pos.mpr h

theorem thm18_collar_diff_zero (a : Int) : condContrast a a = 0 :=
  Int.sub_self a

theorem thm19_aless_gap_even_swap (kappa gamma g : Int) :
    alessGapScaled gamma kappa g = alessGapScaled kappa gamma g := by
  dsimp [alessGapScaled]
  have hflip : gamma - kappa = -(kappa - gamma) := by
    have s1 : gamma - kappa = gamma + -kappa := Int.sub_eq_add_neg
    have s2 : kappa - gamma = kappa + -gamma := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm gamma (-kappa)]
  have hsq : (-(kappa - gamma)) * (-(kappa - gamma)) = (kappa - gamma) * (kappa - gamma) := by
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hflip, hsq]

theorem thm20_dyadic_midpoint_contained (aNum aDen : Int) (h : aNum < aDen) :
    aNum < aDen ∧ aDen < 2 * aDen - aNum := by
  have h2 : aDen + aDen = 2 * aDen := by
    have ht : (2 : Int) = 1 + 1 := by decide
    rw [ht, Int.add_mul, Int.one_mul]
  have hp : 0 < aDen - aNum := Int.sub_pos.mpr h
  have ha := Int.add_lt_add_left hp aDen
  rw [Int.add_zero] at ha
  have s1 : aDen + (aDen - aNum) = 2 * aDen - aNum := by
    have e1 : aDen - aNum = aDen + -aNum := Int.sub_eq_add_neg
    have e2 : 2 * aDen - aNum = 2 * aDen + -aNum := Int.sub_eq_add_neg
    rw [e1, e2, ← Int.add_assoc aDen aDen (-aNum), h2]
  rw [s1] at ha
  exact And.intro h ha

end HolderConductivityBootstrapBounds
