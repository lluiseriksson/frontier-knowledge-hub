-- SkatCanonicalLeaguePlay.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10070

namespace SkatCanonicalLeaguePlay

def trumpValue (base spitzen schn schw : Int) : Int :=
  base * (1 + spitzen + schn + schw)

def declarerMargin (eDec : Int) : Int := eDec - 61

def defendersMargin (eDef : Int) : Int := eDef - 60

def explainedNum (varG varRes : Int) : Int := varG - varRes

theorem trumpValue_pos (base spitzen schn schw : Int)
    (hb : 0 < base) (hs : 1 <= spitzen) (h1 : 0 <= schn) (h2 : 0 <= schw) :
    0 < trumpValue base spitzen schn schw := by
  dsimp [trumpValue]
  have h1s : 0 < 1 + spitzen := Int.add_pos_of_pos_of_nonneg (by decide) (Int.le_trans (by decide) hs)
  have h1ss : 0 < 1 + spitzen + schn := Int.add_pos_of_pos_of_nonneg h1s h1
  have hsum : 0 < 1 + spitzen + schn + schw := Int.add_pos_of_pos_of_nonneg h1ss h2
  exact Int.mul_pos hb hsum

theorem trumpValue_min_doubled (base spitzen schn schw : Int)
    (hb : 0 < base) (hs : 1 <= spitzen) (h1 : 0 <= schn) (h2 : 0 <= schw) :
    2 * base <= trumpValue base spitzen schn schw := by
  dsimp [trumpValue]
  have hle1 : 2 <= 1 + spitzen := Int.add_le_add_left hs 1
  have hle2 : 2 <= 1 + spitzen + schn := by
    have ha := Int.add_le_add_left h1 (1 + spitzen)
    rw [Int.add_zero] at ha
    exact Int.le_trans hle1 ha
  have hle3 : 2 <= 1 + spitzen + schn + schw := by
    have ha := Int.add_le_add_left h2 (1 + spitzen + schn)
    rw [Int.add_zero] at ha
    exact Int.le_trans hle2 ha
  have hm := Int.mul_le_mul_of_nonneg_left hle3 (Int.le_of_lt hb)
  rw [Int.mul_comm base 2] at hm
  exact hm

theorem trumpValue_monotone_spitzen (base s1 s2 schn schw : Int)
    (hb : 0 <= base) (hle : s1 <= s2) :
    trumpValue base s1 schn schw <= trumpValue base s2 schn schw := by
  dsimp [trumpValue]
  have h1 : 1 + s1 <= 1 + s2 := Int.add_le_add_left hle 1
  have h2 : 1 + s1 + schn <= 1 + s2 + schn := Int.add_le_add_right h1 schn
  have h3 : 1 + s1 + schn + schw <= 1 + s2 + schn + schw := Int.add_le_add_right h2 schw
  exact Int.mul_le_mul_of_nonneg_left h3 hb

theorem trumpValue_monotone_base (b1 b2 spitzen schn schw : Int)
    (hb : b1 <= b2) (hs : 0 <= 1 + spitzen + schn + schw) :
    trumpValue b1 spitzen schn schw <= trumpValue b2 spitzen schn schw := by
  dsimp [trumpValue]
  exact Int.mul_le_mul_of_nonneg_right hb hs

theorem trumpValue_schneider_gain (base spitzen : Int) :
    trumpValue base spitzen 1 0 - trumpValue base spitzen 0 0 = base := by
  dsimp [trumpValue]
  rw [← Int.mul_sub]
  have h : (1 + spitzen + 1 + 0) - (1 + spitzen + 0 + 0) = 1 := by
    rw [Int.add_zero, Int.add_zero, Int.sub_eq_add_neg, Int.neg_add]
    have ha : 1 + spitzen + 1 + (-(1 + spitzen) + -0) =
        ((1 + spitzen) + -(1 + spitzen)) + 1 + 0 := by
      have hz : (-0 : Int) = 0 := rfl
      rw [hz]
      ac_rfl
    rw [ha, Int.add_right_neg, Int.zero_add, Int.add_zero]
  rw [h, Int.mul_one]

theorem trumpValue_schwarz_gain (base spitzen : Int) :
    trumpValue base spitzen 1 1 - trumpValue base spitzen 1 0 = base := by
  dsimp [trumpValue]
  rw [← Int.mul_sub]
  have h : (1 + spitzen + 1 + 1) - (1 + spitzen + 1 + 0) = 1 := by
    rw [Int.add_zero, Int.sub_eq_add_neg]
    have ha : (1 + spitzen + 1 + 1) + -(1 + spitzen + 1) =
        ((1 + spitzen + 1) + -(1 + spitzen + 1)) + 1 := by ac_rfl
    rw [ha, Int.add_right_neg, Int.zero_add]
  rw [h, Int.mul_one]

theorem eye_sum_symmetry (eDec eDef : Int) (hsum : eDec + eDef = 120) :
    eDef = 120 - eDec := by
  have h : eDef = (eDec + eDef) - eDec := by
    rw [Int.sub_eq_add_neg]
    have ha : (eDec + eDef) + -eDec = (eDec + -eDec) + eDef := by ac_rfl
    rw [ha, Int.add_right_neg, Int.zero_add]
  rw [h, hsum]

theorem declarer_win_excludes_defenders (eDec eDef : Int)
    (hsum : eDec + eDef = 120) (hwin : 61 <= eDec) :
    eDef < 60 := by
  have heq := eye_sum_symmetry eDec eDef hsum
  rw [heq]
  have hpos : 0 < 60 - (120 - eDec) := by
    have hsimp : 60 - (120 - eDec) = eDec - 60 := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.sub_eq_add_neg]
      have h120 : (120 : Int) = 60 + 60 := rfl
      rw [h120, Int.neg_add]
      have ha : 60 + (-60 + -60 + eDec) = (60 + -60) + (eDec + -60) := by ac_rfl
      rw [ha, Int.add_right_neg, Int.zero_add]
    rw [hsimp]
    exact Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (60 : Int) < 61) hwin)
  exact Int.sub_pos.mp hpos

theorem defenders_win_excludes_declarer (eDec eDef : Int)
    (hsum : eDec + eDef = 120) (hwin : 60 <= eDef) :
    eDec < 61 := by
  have heq : eDec = 120 - eDef := by
    have h : eDec = (eDec + eDef) - eDef := by
      rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
    rw [h, hsum]
  rw [heq]
  have hpos : 0 < 61 - (120 - eDef) := by
    have hsimp : 61 - (120 - eDef) = eDef - 59 := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.sub_eq_add_neg]
      have h120 : (120 : Int) = 61 + 59 := rfl
      rw [h120, Int.neg_add]
      have ha : 61 + (-61 + -59 + eDef) = (61 + -61) + (eDef + -59) := by ac_rfl
      rw [ha, Int.add_right_neg, Int.zero_add]
    rw [hsimp]
    exact Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (59 : Int) < 60) hwin)
  exact Int.sub_pos.mp hpos

theorem exact_one_winner_disjunction (eDec eDef : Int) (hsum : eDec + eDef = 120) :
    61 <= eDec ∨ 60 <= eDef := by
  if h : eDec <= 60 then
    apply Or.inr
    have heq := eye_sum_symmetry eDec eDef hsum
    rw [heq]
    have hpos : 0 <= (120 - eDec) - 60 := by
      have hsimp : (120 - eDec) - 60 = 60 - eDec := by
        rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
        have h120 : (120 : Int) = 60 + 60 := rfl
        rw [h120]
        have ha : (60 + 60) + -eDec + -60 = (60 + -60) + (60 + -eDec) := by ac_rfl
        rw [ha, Int.add_right_neg, Int.zero_add]
      rw [hsimp]
      exact Int.sub_nonneg.mpr h
    exact Int.sub_nonneg.mp hpos
  else
    exact Or.inl (Int.lt_of_not_ge h)

theorem zero_sum_threshold_margin_sum (eDec eDef : Int) (hsum : eDec + eDef = 120) :
    declarerMargin eDec + defendersMargin eDef = -1 := by
  dsimp [declarerMargin, defendersMargin]
  have h : (eDec - 61) + (eDef - 60) = (eDec + eDef) - 121 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have h121 : (121 : Int) = 61 + 60 := rfl
    rw [h121, Int.neg_add]
    ac_rfl
  rw [h, hsum]
  decide

theorem declarer_margin_nonneg_iff (eDec : Int) :
    0 <= declarerMargin eDec ↔ 61 <= eDec :=
  Int.sub_nonneg

theorem defenders_margin_nonneg_iff (eDef : Int) :
    0 <= defendersMargin eDef ↔ 60 <= eDef :=
  Int.sub_nonneg

theorem schneider_eye_threshold_exclusivity (eDec eDef : Int)
    (hsum : eDec + eDef = 120) (hschn : 90 <= eDec) :
    eDef <= 30 := by
  have heq := eye_sum_symmetry eDec eDef hsum
  rw [heq]
  have hneg : -eDec <= -90 := Int.neg_le_neg hschn
  have ha := Int.add_le_add_left hneg 120
  simpa [Int.sub_eq_add_neg] using ha

theorem schwarz_eye_full_sweep (eDec eDef : Int)
    (hsum : eDec + eDef = 120) (hzero : eDef = 0) :
    eDec = 120 := by
  rw [hzero, Int.add_zero] at hsum
  exact hsum

theorem explained_num_le_varG (varG varRes : Int) (hres : 0 <= varRes) :
    explainedNum varG varRes <= varG := by
  dsimp [explainedNum]
  have hsub : 0 <= varG - (varG - varRes) := by
    have heq : varG - (varG - varRes) = varRes := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have ha : varG + (-varG + varRes) = (varG + -varG) + varRes := by ac_rfl
      rw [ha, Int.add_right_neg, Int.zero_add]
    rwa [heq]
  exact Int.sub_nonneg.mp hsub

theorem explained_num_exact_fit (varG : Int) :
    explainedNum varG 0 = varG := by
  dsimp [explainedNum]
  exact Int.sub_zero varG

theorem explained_num_zero_when_equal (varG : Int) :
    explainedNum varG varG = 0 := by
  dsimp [explainedNum]
  exact Int.sub_self varG

theorem residual_square_nonneg (g v : Int) :
    0 <= (g - v) * (g - v) := by
  let t := g - v
  if ht : 0 <= t then
    exact Int.mul_nonneg ht ht
  else
    have hlt : t < 0 := Int.lt_of_not_ge ht
    have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr hlt)
    have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
    rw [← Int.neg_mul_neg t t]
    exact Int.mul_nonneg hneg hneg

theorem deck_total_from_four_suits_plus_jacks :
    4 * (11 + 10 + 4 + 3 + 0 + 0 + 0 + 0) + 4 * 2 = 120 := by
  decide

end SkatCanonicalLeaguePlay
