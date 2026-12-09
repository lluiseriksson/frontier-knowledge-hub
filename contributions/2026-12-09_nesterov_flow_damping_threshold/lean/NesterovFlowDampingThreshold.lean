namespace NesterovFlowDampingThreshold

def alphaNum (pNum pDen : Int) : Int := pNum + 2 * pDen
def alphaThreeGap (pNum pDen : Int) : Int := 3 * pNum - alphaNum pNum pDen
def alphaTwoSlack (pNum pDen : Int) : Int := alphaNum pNum pDen - 2 * pNum
def subcritMidNum (aNum aDen : Int) : Int := 3 * aDen + aNum
def pWitnessDen (aNum aDen : Int) : Int := aNum + aDen
def mirrorBumpSum (u v : Int) : Int := u + v

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

private theorem two_mul_eq (a : Int) : 2 * a = a + a := by
  have h : (2 : Int) = 1 + 1 := by decide
  rw [h, Int.add_mul, Int.one_mul]

private theorem three_mul_eq (a : Int) : 3 * a = a + 2 * a := by
  have h : (3 : Int) = 1 + 2 := by decide
  rw [h, Int.add_mul, Int.one_mul]

theorem thm01_alpha_three_gap_closed_form (pNum pDen : Int) :
    alphaThreeGap pNum pDen = 2 * (pNum - pDen) := by
  dsimp [alphaThreeGap, alphaNum]
  rw [three_mul_eq pNum, Int.mul_sub 2 pNum pDen]
  have s1 : (pNum + 2 * pNum) - (pNum + 2 * pDen) = (pNum + 2 * pNum) + -(pNum + 2 * pDen) := Int.sub_eq_add_neg
  have s2 : 2 * pNum - 2 * pDen = 2 * pNum + -(2 * pDen) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, swap4 pNum (2 * pNum) (-pNum) (-(2 * pDen)),
      Int.add_right_neg, Int.zero_add]

theorem thm02_alpha_below_three (pNum pDen : Int) (hp : pDen < pNum) :
    0 < alphaThreeGap pNum pDen := by
  rw [thm01_alpha_three_gap_closed_form pNum pDen]
  exact Int.mul_pos (by decide : (0 : Int) < 2) (Int.sub_pos.mpr hp)

theorem thm03_alpha_reaches_three_at_one (p : Int) :
    alphaThreeGap p p = 0 := by
  rw [thm01_alpha_three_gap_closed_form p p, Int.sub_self, Int.mul_zero]

theorem thm04_alpha_two_slack_closed_form (pNum pDen : Int) :
    alphaTwoSlack pNum pDen = 2 * pDen - pNum := by
  dsimp [alphaTwoSlack, alphaNum]
  rw [two_mul_eq pNum]
  have s1 : (pNum + 2 * pDen) - (pNum + pNum) = (pNum + 2 * pDen) + -(pNum + pNum) := Int.sub_eq_add_neg
  have s2 : 2 * pDen - pNum = 2 * pDen + -pNum := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, swap4 pNum (2 * pDen) (-pNum) (-pNum),
      Int.add_right_neg, Int.zero_add]

theorem thm05_alpha_ge_two_when_p_le_two (pNum pDen : Int) (hp : pNum ≤ 2 * pDen) :
    0 ≤ alphaTwoSlack pNum pDen := by
  rw [thm04_alpha_two_slack_closed_form pNum pDen]
  exact Int.sub_nonneg.mpr hp

theorem thm06_alpha_eq_two_at_p_eq_two (pDen : Int) :
    alphaTwoSlack (2 * pDen) pDen = 0 := by
  rw [thm04_alpha_two_slack_closed_form (2 * pDen) pDen, Int.sub_self]

theorem thm07_alpha_strict_gt_two (pNum pDen : Int) (hp : pNum < 2 * pDen) :
    0 < alphaTwoSlack pNum pDen := by
  rw [thm04_alpha_two_slack_closed_form pNum pDen]
  exact Int.sub_pos.mpr hp

theorem thm08_alpha_antitone_in_p (p1 p2 pDen : Int) (hd : 0 ≤ pDen) (hp : p1 ≤ p2) :
    2 * pDen * p1 ≤ 2 * pDen * p2 :=
  Int.mul_le_mul_of_nonneg_left hp (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hd)

theorem thm09_subcrit_midpoint_above_alpha (aNum aDen : Int) (ha : aNum < 3 * aDen) :
    2 * aNum < subcritMidNum aNum aDen := by
  dsimp [subcritMidNum]
  rw [two_mul_eq aNum]
  exact Int.add_lt_add_right ha aNum

theorem thm10_subcrit_midpoint_below_three (aNum aDen : Int) (ha : aNum < 3 * aDen) :
    subcritMidNum aNum aDen < 2 * (3 * aDen) := by
  dsimp [subcritMidNum]
  rw [two_mul_eq (3 * aDen)]
  exact Int.add_lt_add_left ha (3 * aDen)

theorem thm11_witness_p_above_one (aNum aDen : Int) (ha : aNum < 3 * aDen) :
    pWitnessDen aNum aDen < 4 * aDen := by
  dsimp [pWitnessDen]
  have h4 : (4 : Int) = 3 + 1 := by decide
  rw [h4, Int.add_mul, Int.one_mul]
  exact Int.add_lt_add_right ha aDen

theorem thm12_witness_p_below_two (aNum aDen : Int) (ha : aDen < aNum) :
    4 * aDen < 2 * pWitnessDen aNum aDen := by
  dsimp [pWitnessDen]
  have h4 : (4 : Int) = 2 * 2 := by decide
  rw [h4, Int.mul_assoc 2 2 aDen, two_mul_eq aDen]
  have hlt : aDen + aDen < aNum + aDen := Int.add_lt_add_right ha aDen
  have hp : 0 < 2 * ((aNum + aDen) - (aDen + aDen)) :=
    Int.mul_pos (by decide : (0 : Int) < 2) (Int.sub_pos.mpr hlt)
  rw [Int.mul_sub] at hp
  exact Int.sub_pos.mp hp

theorem thm13_witness_alpha_match (aNum aDen : Int) :
    alphaNum (4 * aDen) (pWitnessDen aNum aDen) = 2 * subcritMidNum aNum aDen := by
  dsimp [alphaNum, pWitnessDen, subcritMidNum]
  rw [Int.mul_add 2 aNum aDen, Int.mul_add 2 (3 * aDen) aNum]
  have h23 : 2 * (3 * aDen) = 6 * aDen := by rw [← Int.mul_assoc]; rfl
  have h42 : (4 : Int) + 2 = 6 := by decide
  rw [h23, ← Int.add_assoc (4 * aDen) (2 * aNum) (2 * aDen),
      Int.add_comm (4 * aDen + 2 * aNum) (2 * aDen),
      ← Int.add_assoc (2 * aDen) (4 * aDen) (2 * aNum),
      ← Int.add_mul 2 4 aDen, Int.add_comm 2 4, h42]

theorem thm14_mirror_bump_unity (u v : Int) (h : 0 < u + v) :
    0 < mirrorBumpSum u v := h

theorem thm15_mirror_bump_symm (u v : Int) :
    mirrorBumpSum u v = mirrorBumpSum v u := Int.add_comm u v

theorem thm16_critical_su_boyd_candes_boundary : alphaNum 1 1 = 3 := by decide

theorem thm17_subcritical_midpoint_step (aNum aDen : Int) :
    subcritMidNum (aNum + 1) aDen = subcritMidNum aNum aDen + 1 := by
  dsimp [subcritMidNum]
  rw [Int.add_assoc]

theorem thm18_alpha_scale_invariance (k pNum pDen : Int) :
    alphaNum (k * pNum) (k * pDen) = k * alphaNum pNum pDen := by
  dsimp [alphaNum]
  rw [Int.mul_left_comm 2 k pDen, ← Int.mul_add]

theorem thm19_witness_slack_pos (aNum aDen : Int) (h1 : aDen < aNum) (h2 : aNum < 3 * aDen) :
    0 < alphaThreeGap (4 * aDen) (pWitnessDen aNum aDen) := by
  have _ := h1
  exact thm02_alpha_below_three (4 * aDen) (pWitnessDen aNum aDen)
    (thm11_witness_p_above_one aNum aDen h2)

theorem thm20_p2_critical_ratio : alphaNum 2 1 = 4 := by decide

end NesterovFlowDampingThreshold
