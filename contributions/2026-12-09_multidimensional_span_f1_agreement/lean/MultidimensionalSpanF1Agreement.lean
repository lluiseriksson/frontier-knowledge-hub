namespace MultidimensionalSpanF1Agreement

def softAgree (w wp : Int) : Int := min w wp
def spanPrecNum (a eps : Int) : Int := a + eps
def spanTotalDen (h g eps : Int) : Int := h + g + 2 * eps
def f1HarmonicCross (a eps h g : Int) : Int :=
  2 * (a + eps) * (a + eps) * ((h + eps) + (g + eps))
def faithScoreNeg (faithW otherW : Int) : Int := -(faithW + otherW)
def faithOnlyNeg (faithW : Int) : Int := -faithW

private theorem two_mul_eq (a : Int) : 2 * a = a + a := by
  have h : (2 : Int) = 1 + 1 := by decide
  rw [h, Int.add_mul, Int.one_mul]

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

theorem thm01_soft_agree_le_left (w wp : Int) :
    softAgree w wp ≤ w := Int.min_le_left w wp

theorem thm02_soft_agree_le_right (w wp : Int) :
    softAgree w wp ≤ wp := Int.min_le_right w wp

theorem thm03_soft_agree_symm (w wp : Int) :
    softAgree w wp = softAgree wp w := Int.min_comm w wp

theorem thm04_soft_agree_nonneg (hw : 0 ≤ w) (hwp : 0 ≤ wp) :
    0 ≤ softAgree w wp := by
  dsimp [softAgree]
  exact Int.le_min.mpr (And.intro hw hwp)

theorem thm05_sema_closed_denom_eq (h g eps : Int) :
    (h + eps) + (g + eps) = spanTotalDen h g eps := by
  dsimp [spanTotalDen]
  rw [two_mul_eq eps, swap4 h eps g eps]

theorem thm06_sema_harmonic_cross_identity (a eps h g : Int) :
    2 * ((a + eps) * (a + eps)) * spanTotalDen h g eps =
      f1HarmonicCross a eps h g := by
  dsimp [f1HarmonicCross]
  rw [← thm05_sema_closed_denom_eq h g eps, Int.mul_assoc 2 (a + eps) (a + eps)]

theorem thm07_sema_precision_le_one (a eps h : Int) (ha : a ≤ h) :
    spanPrecNum a eps ≤ spanPrecNum h eps := by
  dsimp [spanPrecNum]
  exact Int.add_le_add_right ha eps

theorem thm08_sema_unit_upper_bound (a eps h g : Int) (ha : 0 ≤ a) (he : 0 ≤ eps)
    (hh : a ≤ h) (hg : a ≤ g) :
    2 * spanPrecNum a eps ≤ spanTotalDen h g eps := by
  dsimp [spanPrecNum, spanTotalDen]
  have _ := ha
  have _ := he
  rw [Int.mul_add 2 a eps, two_mul_eq a]
  exact Int.add_le_add_right (Int.add_le_add hh hg) (2 * eps)

theorem thm09_sema_full_agreement_unit (a eps : Int) :
    2 * spanPrecNum a eps = spanTotalDen a a eps := by
  dsimp [spanPrecNum, spanTotalDen]
  rw [Int.mul_add 2 a eps, two_mul_eq a]

theorem thm10_sema_pos_numerator (a eps : Int) (ha : 0 ≤ a) (he : 0 < eps) :
    0 < spanPrecNum a eps := by
  dsimp [spanPrecNum]
  have ha0 := Int.add_lt_add_left he a
  rw [Int.add_zero] at ha0
  exact Int.lt_of_le_of_lt ha ha0

theorem thm11_sema_monotone_in_a (a1 a2 eps : Int) (ha : a1 ≤ a2) :
    2 * spanPrecNum a1 eps ≤ 2 * spanPrecNum a2 eps := by
  dsimp [spanPrecNum]
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right ha eps) (by decide : (0 : Int) ≤ 2)

theorem thm12_faith_score_ge_total_score (faithW otherW : Int) (ho : 0 ≤ otherW) :
    faithScoreNeg faithW otherW ≤ faithOnlyNeg faithW := by
  dsimp [faithScoreNeg, faithOnlyNeg]
  have ha := Int.add_le_add_left ho faithW
  rw [Int.add_zero] at ha
  exact Int.neg_le_neg ha

theorem thm13_total_score_nonpos (faithW otherW : Int) (hf : 0 ≤ faithW) (ho : 0 ≤ otherW) :
    faithScoreNeg faithW otherW ≤ 0 := by
  dsimp [faithScoreNeg]
  have hn := Int.neg_le_neg (Int.add_nonneg hf ho)
  rw [Int.neg_zero] at hn
  exact hn

theorem thm14_soft_agree_self (w : Int) : softAgree w w = w :=
  Int.min_self w

theorem thm15_mbr_weighted_bound (u1 u2 lo hi : Int)
    (h1l : lo ≤ u1) (h2l : lo ≤ u2) (h1h : u1 ≤ hi) (h2h : u2 ≤ hi) :
    2 * lo ≤ u1 + u2 ∧ u1 + u2 ≤ 2 * hi := by
  rw [two_mul_eq lo, two_mul_eq hi]
  exact And.intro (Int.add_le_add h1l h2l) (Int.add_le_add h1h h2h)

theorem thm16_sema_harmonic_mean_le_max (p r : Int) (hp : 0 ≤ p) (hr : 0 ≤ r) (hpr : p ≤ r) :
    2 * p * r ≤ (p + r) * r := by
  have _ := hp
  have h1 : p + p ≤ p + r := Int.add_le_add_left hpr p
  rw [two_mul_eq p]
  exact Int.mul_le_mul_of_nonneg_right h1 hr

theorem thm17_sema_harmonic_mean_ge_min (p r : Int) (hp : 0 ≤ p) (hpr : p ≤ r) :
    p * (p + r) ≤ 2 * p * r := by
  have h1 : p + p ≤ p + r := Int.add_le_add_left hpr p
  have _ := h1
  rw [Int.mul_add p p r, Int.mul_assoc 2 p r, two_mul_eq (p * r)]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hpr hp) (p * r)

theorem thm18_soft_agree_monotone_left (w1 w2 wp : Int) (hw : w1 ≤ w2) :
    softAgree w1 wp ≤ softAgree w2 wp := by
  dsimp [softAgree]
  exact Int.le_min.mpr (And.intro (Int.le_trans (Int.min_le_left w1 wp) hw) (Int.min_le_right w1 wp))

theorem thm19_zero_agree_smoothed_pos (eps : Int) (he : 0 < eps) :
    0 < spanPrecNum 0 eps := by
  dsimp [spanPrecNum]
  rw [Int.zero_add]
  exact he

theorem thm20_faith_only_equal_when_zero_other (faithW : Int) :
    faithScoreNeg faithW 0 = faithOnlyNeg faithW := by
  dsimp [faithScoreNeg, faithOnlyNeg]
  rw [Int.add_zero]

end MultidimensionalSpanF1Agreement
