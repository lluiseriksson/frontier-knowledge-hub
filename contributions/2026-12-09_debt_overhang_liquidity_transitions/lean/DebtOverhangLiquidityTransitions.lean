-- DebtOverhangLiquidityTransitions.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10055

namespace DebtOverhangLiquidityTransitions

def posPart (x : Int) : Int := if 0 <= x then x else 0

def negPart (x : Int) : Int := if x <= 0 then -x else 0

def debtFloorGap (y1 r aAbs : Int) : Int := y1 - r * aAbs

def overhangMargin (rho wPlus y0 : Int) : Int := rho * wPlus - y0

def nextWealth (r a y c : Int) : Int := r * a + y - c

theorem posPart_nonneg (x : Int) : 0 <= posPart x := by
  dsimp [posPart]
  split
  · assumption
  · exact Int.le_refl 0

theorem negPart_nonneg (x : Int) : 0 <= negPart x := by
  dsimp [negPart]
  split
  · rename_i h
    have hs : 0 <= 0 - x := Int.sub_nonneg.mpr h
    simpa [Int.zero_sub] using hs
  · exact Int.le_refl 0

theorem decomposition_pos_minus_neg (x : Int) :
    posPart x - negPart x = x := by
  dsimp [posPart, negPart]
  split
  · rename_i hp
    split
    · rename_i hn
      have hz : x = 0 := Int.le_antisymm hn hp
      rw [hz]; rfl
    · exact Int.sub_zero x
  · rename_i hnp
    split
    · rw [Int.zero_sub, Int.neg_neg]
    · rename_i hnn
      exact absurd (Int.le_of_lt (Int.lt_of_not_ge hnp)) hnn

theorem mean_zero_two_agent_balance (a1 a2 : Int) (hsum : a1 + a2 = 0) :
    posPart a1 + posPart a2 = negPart a1 + negPart a2 := by
  have d1 := decomposition_pos_minus_neg a1
  have d2 := decomposition_pos_minus_neg a2
  have hdiff : (posPart a1 + posPart a2) - (negPart a1 + negPart a2) =
      (posPart a1 - negPart a1) + (posPart a2 - negPart a2) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  rw [d1, d2, hsum] at hdiff
  exact Int.sub_eq_zero.mp hdiff

theorem mean_zero_three_agent_balance (a1 a2 a3 : Int) (hsum : a1 + a2 + a3 = 0) :
    posPart a1 + posPart a2 + posPart a3 = negPart a1 + negPart a2 + negPart a3 := by
  have d1 := decomposition_pos_minus_neg a1
  have d2 := decomposition_pos_minus_neg a2
  have d3 := decomposition_pos_minus_neg a3
  have hdiff : (posPart a1 + posPart a2 + posPart a3) -
      (negPart a1 + negPart a2 + negPart a3) =
      (posPart a1 - negPart a1) + (posPart a2 - negPart a2) + (posPart a3 - negPart a3) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  rw [d1, d2, d3, hsum] at hdiff
  exact Int.sub_eq_zero.mp hdiff

theorem abs_sum_equals_twice_pos_mean_zero (a1 a2 : Int) (hsum : a1 + a2 = 0) :
    (posPart a1 + negPart a1) + (posPart a2 + negPart a2) =
      2 * (posPart a1 + posPart a2) := by
  have hb := mean_zero_two_agent_balance a1 a2 hsum
  have ha : (posPart a1 + negPart a1) + (posPart a2 + negPart a2) =
      (posPart a1 + posPart a2) + (negPart a1 + negPart a2) := by ac_rfl
  rw [ha, hb]
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul, Int.one_mul]

theorem debtFloorGap_pos_below_ceiling (y1 r aAbs : Int)
    (hlt : r * aAbs < y1) :
    0 < debtFloorGap y1 r aAbs :=
  Int.sub_pos.mpr hlt

theorem debtFloorGap_cleared_invariant_band (y1 rcLo rcHi rDen rNum aAbs : Int)
    (ha : 0 < aAbs) (hd : 0 < rDen) (hband : rNum <= rcHi * rDen) (hceil : rcHi < rcLo)
    (hlim : rcLo * aAbs <= y1) :
    rNum * aAbs < y1 * rDen := by
  have hs1 : rNum * aAbs <= (rcHi * rDen) * aAbs :=
    Int.mul_le_mul_of_nonneg_right hband (Int.le_of_lt ha)
  have hre : (rcHi * rDen) * aAbs = rDen * (rcHi * aAbs) := by ac_rfl
  rw [hre] at hs1
  have hs2 : rcHi * aAbs < rcLo * aAbs := Int.mul_lt_mul_of_pos_right hceil ha
  have hs3 : rDen * (rcHi * aAbs) < rDen * (rcLo * aAbs) := Int.mul_lt_mul_of_pos_left hs2 hd
  have hs4 : rDen * (rcLo * aAbs) <= rDen * y1 :=
    Int.mul_le_mul_of_nonneg_left hlim (Int.le_of_lt hd)
  rw [Int.mul_comm rDen y1] at hs4
  exact Int.lt_of_le_of_lt hs1 (Int.lt_of_lt_of_le hs3 hs4)

theorem overhangMargin_pos_iff (rho wPlus y0 : Int) :
    0 < overhangMargin rho wPlus y0 ↔ y0 < rho * wPlus :=
  Int.sub_pos

theorem overhangMargin_monotone_wealth (rho w1 w2 y0 : Int) (hr : 0 <= rho) (hw : w1 <= w2) :
    overhangMargin rho w1 y0 <= overhangMargin rho w2 y0 := by
  dsimp [overhangMargin]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hw hr) (-y0)

theorem overhangMargin_zero_wealth_neg (rho y0 : Int) (hy : 0 < y0) :
    overhangMargin rho 0 y0 < 0 := by
  dsimp [overhangMargin]
  rw [Int.mul_zero, Int.zero_sub]
  have hp : 0 < 0 - (-y0) := by
    rw [Int.zero_sub, Int.neg_neg]
    exact hy
  exact Int.sub_pos.mp hp

theorem nextWealth_monotone_asset (r a1 a2 y c : Int) (hr : 0 <= r) (ha : a1 <= a2) :
    nextWealth r a1 y c <= nextWealth r a2 y c := by
  dsimp [nextWealth]
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left ha hr) y) (-c)

theorem nextWealth_antitone_consumption (r a y c1 c2 : Int) (hc : c1 <= c2) :
    nextWealth r a y c2 <= nextWealth r a y c1 := by
  dsimp [nextWealth]
  exact Int.add_le_add_left (Int.neg_le_neg hc) (r * a + y)

theorem aggregate_net_wealth_zero_of_clearing (a1 a2 r y1 y2 c1 c2 : Int)
    (ha : a1 + a2 = 0) (hy : y1 + y2 = c1 + c2) :
    nextWealth r a1 y1 c1 + nextWealth r a2 y2 c2 = 0 := by
  dsimp [nextWealth]
  have hs : (r * a1 + y1 - c1) + (r * a2 + y2 - c2) =
      r * (a1 + a2) + ((y1 + y2) - (c1 + c2)) := by
    rw [Int.mul_add]
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  rw [hs, ha, Int.mul_zero, hy, Int.sub_self, Int.add_zero]

theorem ceiling_product_exact (y1 aAbs : Int) :
    debtFloorGap y1 0 aAbs = y1 := by
  dsimp [debtFloorGap]
  rw [Int.zero_mul, Int.sub_zero]

theorem positive_part_additive_split (x : Int) (hx : 0 <= x) :
    posPart x + negPart x = x := by
  have d := decomposition_pos_minus_neg x
  have hn : negPart x = 0 := by
    dsimp [negPart]
    split
    · rename_i hx0; rw [Int.le_antisymm hx0 hx]; rfl
    · rfl
  rw [hn, Int.add_zero]
  rw [hn, Int.sub_zero] at d
  exact d

theorem posPart_le_of_le (x y : Int) (h : x <= y) : posPart x <= posPart y := by
  dsimp [posPart]
  split
  · rename_i hx
    split
    · exact h
    · rename_i hny; exact absurd (Int.le_trans hx h) hny
  · split
    · assumption
    · exact Int.le_refl 0

theorem negPart_antitone_of_le (x y : Int) (h : x <= y) : negPart y <= negPart x := by
  dsimp [negPart]
  split
  · rename_i hy
    split
    · exact Int.neg_le_neg h
    · rename_i hnx; exact absurd (Int.le_trans h hy) hnx
  · split
    · rename_i hx
      have hs : 0 <= 0 - x := Int.sub_nonneg.mpr hx
      simpa [Int.zero_sub] using hs
    · exact Int.le_refl 0

theorem ceiling_gap_monotone_in_income (y1 y2 r aAbs : Int) (hy : y1 <= y2) :
    debtFloorGap y1 r aAbs <= debtFloorGap y2 r aAbs := by
  dsimp [debtFloorGap]
  exact Int.add_le_add_right hy (-(r * aAbs))

theorem zero_rate_no_bond_income (a y c : Int) :
    nextWealth 0 a y c = y - c := by
  dsimp [nextWealth]
  rw [Int.zero_mul, Int.zero_add]

end DebtOverhangLiquidityTransitions
