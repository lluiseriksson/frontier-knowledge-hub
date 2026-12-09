namespace DynamicPropFairClustering

def alphaSlack (alpha dNew dCurr : Int) : Int := alpha * dNew - dCurr
def ballDoublingSlack (ballG rNkc : Int) : Int := 2 * ballG - 2 * rNkc
def swapCard (sz : Int) : Int := (sz + 1) - 1
def pfCoalitionGap (n k coalSize : Int) : Int := n - k * coalSize

theorem thm01_swap_cardinality_conserved (sz : Int) :
    swapCard sz = sz := by
  dsimp [swapCard]
  have s1 : sz + 1 - 1 = sz + 1 + -(1 : Int) := Int.sub_eq_add_neg
  rw [s1, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem thm02_double_swap_cardinality (sz : Int) :
    swapCard (swapCard sz) = sz := by
  rw [thm01_swap_cardinality_conserved sz, thm01_swap_cardinality_conserved sz]

theorem thm03_ball_chain_transitivity (dTwoR ballGp twoBallG : Int)
    (h1 : dTwoR < ballGp) (h2 : ballGp ≤ twoBallG) :
    dTwoR < twoBallG := Int.lt_of_lt_of_le h1 h2

theorem thm04_half_ball_iff_double_r (rNkc ballGp : Int) :
    rNkc * 2 < ballGp → 2 * rNkc < ballGp := by
  rw [Int.mul_comm rNkc 2]
  exact id

theorem thm05_ball_doubling_slack_pos (rNkc ballGp ballG : Int)
    (h1 : 2 * rNkc < ballGp) (h2 : ballGp ≤ 2 * ballG) :
    0 < ballDoublingSlack ballG rNkc := by
  dsimp [ballDoublingSlack]
  exact Int.sub_pos.mpr (Int.lt_of_lt_of_le h1 h2)

theorem thm06_ball_doubling_factor_nonneg (ballG : Int) (h : 0 ≤ ballG) :
    0 ≤ 2 * ballG := Int.mul_nonneg (by decide : (0 : Int) ≤ 2) h

theorem thm07_alpha_pf_slack_nonneg (alpha dNew dCurr : Int)
    (h : dCurr ≤ alpha * dNew) :
    0 ≤ alphaSlack alpha dNew dCurr := by
  dsimp [alphaSlack]
  exact Int.sub_nonneg.mpr h

theorem thm08_alpha_pf_blocking_neg (alpha dNew dCurr : Int)
    (h : alpha * dNew < dCurr) :
    alphaSlack alpha dNew dCurr < 0 := by
  dsimp [alphaSlack]
  have hp := Int.sub_pos.mpr h
  have hn := Int.neg_lt_neg hp
  have hflip : -(dCurr - alpha * dNew) = alpha * dNew - dCurr := by
    have s1 : dCurr - alpha * dNew = dCurr + -(alpha * dNew) := Int.sub_eq_add_neg
    have s2 : alpha * dNew - dCurr = alpha * dNew + -dCurr := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm (-dCurr) (alpha * dNew)]
  rw [Int.neg_zero, hflip] at hn
  exact hn

theorem thm09_alpha_pf_monotone_in_alpha (dNew dCurr a1 a2 : Int)
    (hd : 0 ≤ dNew) (ha : a1 ≤ a2) :
    alphaSlack a1 dNew dCurr ≤ alphaSlack a2 dNew dCurr := by
  dsimp [alphaSlack]
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right ha hd) dCurr

theorem thm10_alpha_pf_triangle_extension (alpha d1 d2 dc dPrime : Int)
    (ha : 0 ≤ alpha) (htri : dPrime ≤ d1 + d2) (hpf : dc ≤ alpha * dPrime) :
    dc ≤ alpha * (d1 + d2) :=
  Int.le_trans hpf (Int.mul_le_mul_of_nonneg_left htri ha)

theorem thm11_coalition_below_quota_pos (n k coalSize : Int)
    (h : k * coalSize < n) :
    0 < pfCoalitionGap n k coalSize := by
  dsimp [pfCoalitionGap]
  exact Int.sub_pos.mpr h

theorem thm12_coalition_blocking_at_least_quota (n k coalSize : Int)
    (h : n ≤ k * coalSize) :
    pfCoalitionGap n k coalSize ≤ 0 := by
  dsimp [pfCoalitionGap]
  have hsub := Int.sub_le_sub_left h n
  rw [Int.sub_self] at hsub
  exact hsub

theorem thm13_consistency_no_recourse_zero_slack (c : Int) :
    alphaSlack 1 c c = 0 := by
  dsimp [alphaSlack]
  rw [Int.one_mul, Int.sub_self]

theorem thm14_ball_radius_factor_monotone (r1 r2 : Int) (h : r1 ≤ r2) :
    2 * r1 ≤ 2 * r2 := Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) ≤ 2)

theorem thm15_diameter_from_radius_bound (d1 d2 rad : Int)
    (h1 : d1 ≤ rad) (h2 : d2 ≤ rad) :
    d1 + d2 ≤ 2 * rad := by
  have h2r : (2 : Int) = 1 + 1 := by decide
  rw [h2r, Int.add_mul, Int.one_mul]
  exact Int.add_le_add h1 h2

theorem thm16_pf_slack_antitone_dCurr (alpha dNew dc1 dc2 : Int) (h : dc1 ≤ dc2) :
    alphaSlack alpha dNew dc2 ≤ alphaSlack alpha dNew dc1 := by
  dsimp [alphaSlack]
  exact Int.sub_le_sub_left h (alpha * dNew)

theorem thm17_ball_doubling_slack_split (ballG rNkc : Int) :
    ballDoublingSlack ballG rNkc = 2 * (ballG - rNkc) := by
  dsimp [ballDoublingSlack]
  rw [← Int.mul_sub]

theorem thm18_coalition_gap_antitone (n k s1 s2 : Int) (hk : 0 ≤ k) (hs : s1 ≤ s2) :
    pfCoalitionGap n k s2 ≤ pfCoalitionGap n k s1 := by
  dsimp [pfCoalitionGap]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hs hk) n

theorem thm19_one_pf_equals_dist_slack (dNew dCurr : Int) :
    alphaSlack 1 dNew dCurr = dNew - dCurr := by
  dsimp [alphaSlack]
  rw [Int.one_mul]

theorem thm20_doubling_chain_additive_gap (a b c : Int) (h1 : a < b) (h2 : b ≤ c) :
    0 < c - a := Int.sub_pos.mpr (Int.lt_of_lt_of_le h1 h2)

end DynamicPropFairClustering
