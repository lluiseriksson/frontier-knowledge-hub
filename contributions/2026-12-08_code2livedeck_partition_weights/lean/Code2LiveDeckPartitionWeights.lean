/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11425
  Ma et al. — Code2LiveDeck Stratified Slide & Element Weight Conservation
  (20 theorems, Init-only).
-/

namespace Code2LiveDeckPartitionWeights

def deckSplit2 (eEmpty : Bool) : Int := if eEmpty then 4 else 2

def horizonMass (nH sizeK wElem : Int) : Int := nH * sizeK * wElem

def stratMix (cMass eMass : Int) : Int := cMass + eMass

theorem deckSplit2_nonempty : deckSplit2 false = 2 := rfl

theorem deckSplit2_empty : deckSplit2 true = 4 := rfl

theorem deckSplit2_pos (b : Bool) : 0 < deckSplit2 b := by
  cases b <;> decide

theorem deckSplit2_le_four (b : Bool) : deckSplit2 b <= 4 := by
  cases b <;> decide

theorem horizonMass_unit (nH sizeK : Int) :
    horizonMass nH sizeK 1 = nH * sizeK := Int.mul_one _

theorem horizonMass_nonneg {nH sizeK wElem : Int}
    (hn : 0 <= nH) (hs : 0 <= sizeK) (hw : 0 <= wElem) :
    0 <= horizonMass nH sizeK wElem :=
  Int.mul_nonneg (Int.mul_nonneg hn hs) hw

theorem horizonMass_mono_w {nH sizeK w1 w2 : Int}
    (hn : 0 <= nH) (hs : 0 <= sizeK) (hw : w1 <= w2) :
    horizonMass nH sizeK w1 <= horizonMass nH sizeK w2 :=
  Int.mul_le_mul_of_nonneg_left hw (Int.mul_nonneg hn hs)

theorem horizonMass_zero_size (nH wElem : Int) : horizonMass nH 0 wElem = 0 := by
  unfold horizonMass
  rw [Int.mul_zero, Int.zero_mul]

theorem stratMix_comm (cMass eMass : Int) : stratMix cMass eMass = stratMix eMass cMass :=
  Int.add_comm cMass eMass

theorem stratMix_nonneg {cMass eMass : Int} (hc : 0 <= cMass) (he : 0 <= eMass) :
    0 <= stratMix cMass eMass :=
  Int.add_nonneg hc he

theorem stratMix_empty_branch (cMass : Int) : stratMix cMass 0 = cMass := Int.add_zero cMass

theorem stratMix_mono_c {c1 c2 eMass : Int} (h : c1 <= c2) :
    stratMix c1 eMass <= stratMix c2 eMass := Int.add_le_add_right h eMass

theorem stratMix_mono_e {cMass e1 e2 : Int} (h : e1 <= e2) :
    stratMix cMass e1 <= stratMix cMass e2 := Int.add_le_add_left h cMass

theorem stratMix_unit_split : stratMix 1 3 = 4 := rfl

theorem stratMix_half_split : stratMix 2 2 = 4 := rfl

theorem strat_three_group_sum (r1 r2 r3 : Int) (h1 : 0 <= r1) (h2 : 0 <= r2) (h3 : 0 <= r3) :
    0 <= r1 + r2 + r3 := Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem strat_group_weight_pos {r L : Int} (hr : 0 < r) (hL : 0 < L) :
    0 < 3 * r * L := Int.mul_pos (Int.mul_pos (by decide) hr) hL

theorem horizonMass_sample : horizonMass 3 4 1 = 12 := rfl

theorem stratMix_sample : stratMix 2 6 = 8 := rfl

theorem deckSplit2_two_le (b : Bool) : 2 <= deckSplit2 b := by
  cases b <;> decide

end Code2LiveDeckPartitionWeights
