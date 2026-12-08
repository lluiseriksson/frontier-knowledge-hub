/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11438
  Kovalchyk et al. — LLM-OpBench Positive Fitness Gain & Rank Probabilities
  (20 theorems, Init-only).
-/

namespace LlmOpbenchPositiveFitnessGain

def posPart (x : Int) : Int := if 0 <= x then x else 0

def fitDelta (fc fp : Int) : Int := posPart fc - posPart fp

def max2 (a b : Int) : Int := if a <= b then b else a

theorem posPart_nonneg (x : Int) : 0 <= posPart x := by
  unfold posPart
  split
  · next h => exact h
  · exact Int.le_refl 0

theorem posPart_ge_self (x : Int) : x <= posPart x := by
  unfold posPart
  split
  · exact Int.le_refl x
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem posPart_zero : posPart 0 = 0 := rfl

theorem posPart_eq_self {x : Int} (h : 0 <= x) : posPart x = x := by
  unfold posPart
  split
  · rfl
  · next hn => exact absurd h hn

theorem posPart_eq_zero {x : Int} (h : x <= 0) : posPart x = 0 := by
  unfold posPart
  split
  · next hp => exact Int.le_antisymm h hp
  · rfl

theorem posPart_mono {a b : Int} (h : a <= b) : posPart a <= posPart b := by
  unfold posPart
  split
  · next ha =>
    split
    · exact h
    · next hnb => exact absurd (Int.le_trans ha h) hnb
  · split
    · next hb => exact hb
    · exact Int.le_refl 0

theorem posPart_idem (x : Int) : posPart (posPart x) = posPart x :=
  posPart_eq_self (posPart_nonneg x)

theorem fitDelta_nonneg_of_beat {fc fp : Int} (h : fp <= fc) : 0 <= fitDelta fc fp :=
  Int.sub_nonneg_of_le (posPart_mono h)

theorem fitDelta_diag (f : Int) : fitDelta f f = 0 := Int.sub_self _

theorem fitDelta_mono_child {c1 c2 fp : Int} (h : c1 <= c2) :
    fitDelta c1 fp <= fitDelta c2 fp :=
  Int.sub_le_sub_right (posPart_mono h) _

theorem fitDelta_anti_parent {fc p1 p2 : Int} (h : p1 <= p2) :
    fitDelta fc p2 <= fitDelta fc p1 :=
  Int.sub_le_sub_left (posPart_mono h) _

theorem fitDelta_pos_gain_nonneg (fc fp : Int) : 0 <= posPart (fitDelta fc fp) :=
  posPart_nonneg _

theorem fitDelta_both_nonpos {fc fp : Int} (hc : fc <= 0) (hp : fp <= 0) :
    fitDelta fc fp = 0 := by
  unfold fitDelta
  rw [posPart_eq_zero hc, posPart_eq_zero hp, Int.sub_self]

theorem max2_ge_left (a b : Int) : a <= max2 a b := by
  unfold max2
  split
  · next h => exact h
  · exact Int.le_refl a

theorem max2_ge_right (a b : Int) : b <= max2 a b := by
  unfold max2
  split
  · exact Int.le_refl b
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem fitDelta_zero_against_max {fc p1 p2 : Int} (h : fc <= max2 p1 p2) :
    posPart (fitDelta fc (max2 p1 p2)) = 0 :=
  posPart_eq_zero (Int.sub_nonpos_of_le (posPart_mono h))

theorem rankGeomWeight_pos {lam : Int} (hl : 0 < lam) : 0 < lam * lam :=
  Int.mul_pos hl hl

theorem posPart_sample_neg : posPart (-7) = 0 := rfl

theorem posPart_sample_pos : posPart 9 = 9 := rfl

theorem fitDelta_sample : fitDelta 10 4 = 6 := rfl

end LlmOpbenchPositiveFitnessGain
