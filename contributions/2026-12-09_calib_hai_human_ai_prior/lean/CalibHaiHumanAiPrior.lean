namespace CalibHaiHumanAiPrior

def diagPriorScaled (k : Int) : Int := 3 * k + 7
def offPriorScaled : Int := 11
def priorContrastScaled (k : Int) : Int := diagPriorScaled k - offPriorScaled
def colPriorSumScaled (k : Int) : Int := diagPriorScaled k + (k - 1) * offPriorScaled
def postAlphaScaled (count : Int) (priorScaled : Int) : Int := 10 * count + priorScaled
def calibGap (accNum confNum : Int) : Int := accNum - confNum
def confPairMargin (pMax pRunner : Int) : Int := pMax - pRunner
def brierTermNum (p y : Int) : Int := (p - y) * (p - y)

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

theorem thm01_diag_prior_at_two : diagPriorScaled 2 = 13 := by rfl

theorem thm02_off_prior_value : offPriorScaled = 11 := by rfl

theorem thm03_contrast_closed_form (k : Int) :
    priorContrastScaled k = 3 * k - 4 := by
  dsimp [priorContrastScaled, diagPriorScaled, offPriorScaled]
  have s1 : (3 * k + 7) - 11 = (3 * k + 7) + -(11 : Int) := Int.sub_eq_add_neg
  have s2 : 3 * k - 4 = 3 * k + -(4 : Int) := Int.sub_eq_add_neg
  have h7 : (7 : Int) + -(11 : Int) = -4 := by decide
  rw [s1, s2, Int.add_assoc, h7]

theorem thm04_contrast_pos (hk : 2 ≤ k) :
    0 < priorContrastScaled k := by
  rw [thm03_contrast_closed_form k]
  have h1 : 6 ≤ 3 * k := Int.mul_le_mul_of_nonneg_left hk (by decide)
  have h2 : 2 ≤ 3 * k - 4 := by
    have ha := Int.sub_le_sub_right h1 4
    have h64 : (6 : Int) - 4 = 2 := by decide
    rw [h64] at ha
    exact ha
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) h2

theorem thm05_diag_strictly_exceeds_off (hk : 2 ≤ k) :
    offPriorScaled < diagPriorScaled k := by
  have hc := thm04_contrast_pos hk
  dsimp [priorContrastScaled] at hc
  have ha := Int.add_lt_add_right hc offPriorScaled
  have s1 : diagPriorScaled k - offPriorScaled = diagPriorScaled k + -offPriorScaled := Int.sub_eq_add_neg
  rw [Int.zero_add, s1, Int.add_assoc, Int.add_left_neg, Int.add_zero] at ha
  exact ha

theorem thm06_col_sum_closed_form (k : Int) :
    colPriorSumScaled k = 14 * k - 4 := by
  dsimp [colPriorSumScaled, diagPriorScaled, offPriorScaled]
  rw [Int.sub_mul, Int.one_mul]
  have s1 : k * 11 - 11 = k * 11 + -(11 : Int) := Int.sub_eq_add_neg
  have s2 : 14 * k - 4 = 14 * k + -(4 : Int) := Int.sub_eq_add_neg
  have h1 : (3 * k + 7) + (k * 11 + -(11 : Int)) = (3 * k + 11 * k) + (7 + -(11 : Int)) := by
    rw [Int.mul_comm k 11, swap4]
  have h2 : 3 * k + 11 * k = 14 * k := by
    rw [← Int.add_mul]
    rfl
  have h3 : (7 : Int) + -(11 : Int) = -4 := by decide
  rw [s1, s2, h1, h2, h3]

theorem thm07_col_sum_pos (hk : 1 ≤ k) :
    0 < colPriorSumScaled k := by
  rw [thm06_col_sum_closed_form k]
  have h1 : 14 ≤ 14 * k := by
    have hm := Int.mul_le_mul_of_nonneg_left hk (by decide : (0 : Int) ≤ 14)
    rw [Int.mul_one] at hm
    exact hm
  have h2 : 10 ≤ 14 * k - 4 := by
    have ha := Int.sub_le_sub_right h1 4
    have h144 : (14 : Int) - 4 = 10 := by decide
    rw [h144] at ha
    exact ha
  exact Int.lt_of_lt_of_le (by decide : (0 : Int) < 10) h2

theorem thm08_diag_prior_step (k : Int) :
    diagPriorScaled (k + 1) = diagPriorScaled k + 3 := by
  dsimp [diagPriorScaled]
  rw [Int.mul_add, Int.mul_one, Int.add_assoc, Int.add_comm 3 7, ← Int.add_assoc]

theorem thm09_col_sum_step (k : Int) :
    colPriorSumScaled (k + 1) = colPriorSumScaled k + 14 := by
  rw [thm06_col_sum_closed_form (k + 1), thm06_col_sum_closed_form k]
  have s1 : (14 * k + 14) - 4 = (14 * k + 14) + -(4 : Int) := Int.sub_eq_add_neg
  have s2 : 14 * k - 4 = 14 * k + -(4 : Int) := Int.sub_eq_add_neg
  rw [Int.mul_add, Int.mul_one, s1, s2,
      Int.add_assoc (14 * k) 14 (-4), Int.add_comm 14 (-4), ← Int.add_assoc]

theorem thm10_col_sum_monotone (hk : k1 ≤ k2) :
    colPriorSumScaled k1 ≤ colPriorSumScaled k2 := by
  rw [thm06_col_sum_closed_form k1, thm06_col_sum_closed_form k2]
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hk (by decide)) 4

theorem thm11_post_alpha_pos (hc : 0 ≤ count) (hp : 0 < priorScaled) :
    0 < postAlphaScaled count priorScaled := by
  dsimp [postAlphaScaled]
  have hm : 0 ≤ 10 * count := Int.mul_nonneg (by decide) hc
  have hs := Int.add_lt_add_left hp (10 * count)
  rw [Int.add_zero] at hs
  exact Int.lt_of_le_of_lt hm hs

theorem thm12_post_alpha_diag_beats_off (hk : 2 ≤ k) (hc : offCount ≤ diagCount) :
    postAlphaScaled offCount offPriorScaled < postAlphaScaled diagCount (diagPriorScaled k) := by
  dsimp [postAlphaScaled]
  have hm : 10 * offCount ≤ 10 * diagCount := Int.mul_le_mul_of_nonneg_left hc (by decide)
  have hp : offPriorScaled < diagPriorScaled k := thm05_diag_strictly_exceeds_off hk
  exact Int.add_lt_add_of_le_of_lt hm hp

theorem thm13_post_alpha_monotone_count (hc : c1 ≤ c2) :
    postAlphaScaled c1 p ≤ postAlphaScaled c2 p := by
  dsimp [postAlphaScaled]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hc (by decide)) p

theorem thm14_prior_diag_dominance_margin (k : Int) :
    14 * diagPriorScaled k - 3 * colPriorSumScaled k = 110 := by
  rw [thm06_col_sum_closed_form k]
  dsimp [diagPriorScaled]
  rw [Int.mul_add, Int.mul_sub]
  have hm1 : 14 * (3 * k) = 42 * k := by rw [← Int.mul_assoc]; rfl
  have hm2 : 3 * (14 * k) = 42 * k := by rw [← Int.mul_assoc]; rfl
  have hm3 : (14 : Int) * 7 = 98 := by decide
  have hm4 : (3 : Int) * 4 = 12 := by decide
  have s1 : 42 * k - 12 = 42 * k + -(12 : Int) := Int.sub_eq_add_neg
  have s2 : (42 * k + 98) - (42 * k + -(12 : Int)) = (42 * k + 98) + -(42 * k + -(12 : Int)) := Int.sub_eq_add_neg
  rw [hm1, hm2, hm3, hm4, s1, s2]
  rw [Int.neg_add, Int.neg_neg, swap4 (42 * k) 98 (-(42 * k)) 12, Int.add_right_neg, Int.zero_add]
  decide

theorem thm15_prior_diag_beats_three_fourteenths (k : Int) :
    3 * colPriorSumScaled k < 14 * diagPriorScaled k := by
  have hm := thm14_prior_diag_dominance_margin k
  have hp : 0 < 14 * diagPriorScaled k - 3 * colPriorSumScaled k := by
    rw [hm]
    decide
  have ha := Int.add_lt_add_right hp (3 * colPriorSumScaled k)
  have s1 : 14 * diagPriorScaled k - 3 * colPriorSumScaled k =
      14 * diagPriorScaled k + -(3 * colPriorSumScaled k) := Int.sub_eq_add_neg
  rw [Int.zero_add, s1, Int.add_assoc, Int.add_left_neg, Int.add_zero] at ha
  exact ha

theorem thm16_calib_gap_zero_iff (h : accNum = confNum) :
    calibGap accNum confNum = 0 := by
  dsimp [calibGap]
  rw [h, Int.sub_self]

theorem thm17_conf_margin_nonneg (h : pRunner ≤ pMax) :
    0 ≤ confPairMargin pMax pRunner := by
  dsimp [confPairMargin]
  exact Int.sub_nonneg.mpr h

theorem thm18_conf_margin_pos (h : pRunner < pMax) :
    0 < confPairMargin pMax pRunner := by
  dsimp [confPairMargin]
  exact Int.sub_pos.mpr h

theorem thm19_brier_term_nonneg (p y : Int) :
    0 ≤ brierTermNum p y := by
  dsimp [brierTermNum]
  cases Int.le_total 0 (p - y) with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -(p - y) := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm20_two_class_col_sum_conservation (c0 c1 : Int) :
    postAlphaScaled c0 (diagPriorScaled 2) + postAlphaScaled c1 offPriorScaled =
      10 * (c0 + c1) + colPriorSumScaled 2 := by
  dsimp [postAlphaScaled, colPriorSumScaled]
  rw [Int.one_mul, swap4 (10 * c0) (diagPriorScaled 2) (10 * c1) offPriorScaled, ← Int.mul_add]

end CalibHaiHumanAiPrior
