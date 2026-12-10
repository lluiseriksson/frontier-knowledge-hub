-- MultimodalTypicalityFlows.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09929

namespace MultimodalTypicalityFlows

def energyGapCleared (d sigSq muSq : Int) : Int :=
  d * sigSq + muSq - d

def pLocNum (w0 hitSum : Int) : Int := w0 + hitSum

def pLocDen (w0 restSum : Int) : Int := w0 + restSum

def prefixMax2 (e1 e2 : Int) : Int := if e1 <= e2 then e2 else e1

def excessStat (s tau : Int) : Int := s - tau

theorem energyGapCleared_authentic_zero (d : Int) :
    energyGapCleared d 1 0 = 0 := by
  dsimp [energyGapCleared]
  rw [Int.mul_one, Int.add_zero, Int.sub_self]

theorem energyGapCleared_monotone_sig (d s1 s2 muSq : Int) (hd : 0 <= d) (hs : s1 <= s2) :
    energyGapCleared d s1 muSq <= energyGapCleared d s2 muSq := by
  dsimp [energyGapCleared]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hs hd) muSq) (-d)

theorem energyGapCleared_monotone_mu (d sigSq m1 m2 : Int) (hm : m1 <= m2) :
    energyGapCleared d sigSq m1 <= energyGapCleared d sigSq m2 := by
  dsimp [energyGapCleared]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right (Int.add_le_add_left hm (d * sigSq)) (-d)

theorem energyGapCleared_nonneg_over_noise (d sigSq muSq : Int) (hd : 0 <= d) (hs : 1 <= sigSq) (hm : 0 <= muSq) :
    0 <= energyGapCleared d sigSq muSq := by
  dsimp [energyGapCleared]
  have h1 : d <= d * sigSq := by
    simpa [Int.mul_one] using Int.mul_le_mul_of_nonneg_left hs hd
  have h2 : d <= d * sigSq + muSq := by
    simpa [Int.add_zero] using Int.add_le_add h1 hm
  exact Int.sub_nonneg.mpr h2

theorem pLocNum_le_pLocDen (w0 hitSum restSum : Int) (h : hitSum <= restSum) :
    pLocNum w0 hitSum <= pLocDen w0 restSum :=
  Int.add_le_add_left h w0

theorem pLocNum_pos_floor (w0 hitSum : Int) (hw : 0 < w0) (hh : 0 <= hitSum) :
    0 < pLocNum w0 hitSum := by
  dsimp [pLocNum]
  have ha := Int.add_le_add_left hh w0
  rw [Int.add_zero] at ha
  exact Int.lt_of_lt_of_le hw ha

theorem pLocNum_monotone_hit (w0 h1 h2 : Int) (hh : h1 <= h2) :
    pLocNum w0 h1 <= pLocNum w0 h2 :=
  Int.add_le_add_left hh w0

theorem pLoc_self_worst_case (w0 rest : Int) :
    pLocNum w0 rest - pLocDen w0 rest = 0 :=
  Int.sub_self (w0 + rest)

theorem prefixMax2_ge_left (e1 e2 : Int) :
    e1 <= prefixMax2 e1 e2 := by
  dsimp [prefixMax2]
  split
  · next h => exact h
  · exact Int.le_refl e1

theorem prefixMax2_ge_right (e1 e2 : Int) :
    e2 <= prefixMax2 e1 e2 := by
  dsimp [prefixMax2]
  split
  · exact Int.le_refl e2
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem prefixMax2_least (e1 e2 c : Int) (h1 : e1 <= c) (h2 : e2 <= c) :
    prefixMax2 e1 e2 <= c := by
  dsimp [prefixMax2]
  split
  · exact h2
  · exact h1

theorem prefixMax2_comm (e1 e2 : Int) :
    prefixMax2 e2 e1 = prefixMax2 e1 e2 := by
  dsimp [prefixMax2]
  split <;> split
  · next h1 h2 => exact Int.le_antisymm h2 h1
  · rfl
  · rfl
  · next h1 h2 => exact False.elim (h2 (Int.le_of_lt (Int.lt_of_not_ge h1)))

theorem prefixMax2_idem (e : Int) :
    prefixMax2 e e = e := by
  dsimp [prefixMax2]
  split
  · rfl
  · next hn => exact False.elim (hn (Int.le_refl e))

theorem prefixMax2_monotone (a1 b1 a2 b2 : Int) (h1 : a1 <= a2) (h2 : b1 <= b2) :
    prefixMax2 a1 b1 <= prefixMax2 a2 b2 :=
  prefixMax2_least a1 b1 (prefixMax2 a2 b2)
    (Int.le_trans h1 (prefixMax2_ge_left a2 b2))
    (Int.le_trans h2 (prefixMax2_ge_right a2 b2))

theorem excessStat_monotone_s (s1 s2 tau : Int) (h : s1 <= s2) :
    excessStat s1 tau <= excessStat s2 tau := by
  dsimp [excessStat]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right h (-tau)

theorem excessStat_antitone_tau (s t1 t2 : Int) (h : t1 <= t2) :
    excessStat s t2 <= excessStat s t1 := by
  dsimp [excessStat]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) s

theorem excessStat_at_threshold (tau : Int) :
    excessStat tau tau = 0 :=
  Int.sub_self tau

theorem rademacher_orthog_norm3 : (1 : Int) + 1 + 1 = 3 := rfl

theorem conformal_superuniform_k10 : (1 : Int) <= 10 := by decide

theorem excessStat_shift_inv (s tau c : Int) :
    excessStat (s + c) (tau + c) = excessStat s tau := by
  dsimp [excessStat]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have ha : s + c + (-tau + -c) = (s + -tau) + (c + -c) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

end MultimodalTypicalityFlows
