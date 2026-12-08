/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11355
  Santos, Cunha & Lima — Humanoid Cost-of-Transport & Foot Separation Bounds
  (20 theorems, Init-only).
-/

namespace HumanoidMorphologyCotBounds

def rectPower (p : Int) : Int := if p <= 0 then 0 else p

def cotClip (val cMax : Int) : Int := if val <= cMax then val else cMax

def footSepSlack (proj dMin : Int) : Int := proj - dMin

theorem rectPower_nonneg (p : Int) : 0 <= rectPower p := by
  unfold rectPower
  split
  · exact Int.le_refl 0
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem rectPower_ge_self (p : Int) : p <= rectPower p := by
  unfold rectPower
  split
  · next h => exact h
  · exact Int.le_refl p

theorem rectPower_zero : rectPower 0 = 0 := rfl

theorem rectPower_nonpos {p : Int} (h : p <= 0) : rectPower p = 0 := by
  unfold rectPower
  split
  · rfl
  · next hn => exact absurd h hn

theorem rectPower_pos {p : Int} (h : 0 <= p) : rectPower p = p := by
  unfold rectPower
  split
  · next hl => exact Int.le_antisymm h hl
  · rfl

theorem rectPower_idem (p : Int) : rectPower (rectPower p) = rectPower p :=
  rectPower_pos (rectPower_nonneg p)

theorem rectPower_mono {a b : Int} (h : a <= b) : rectPower a <= rectPower b := by
  unfold rectPower
  split
  · split
    · exact Int.le_refl 0
    · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)
  · next hn1 =>
    split
    · next hb0 => exact absurd (Int.le_trans h hb0) hn1
    · exact h

theorem rectPower_subadd (a b : Int) : rectPower (a + b) <= rectPower a + rectPower b := by
  cases (inferInstance : Decidable (a + b <= 0)) with
  | isTrue h =>
    rw [rectPower_nonpos h]
    exact Int.add_nonneg (rectPower_nonneg a) (rectPower_nonneg b)
  | isFalse hnab =>
    have hl : rectPower (a + b) = a + b := by
      unfold rectPower
      split
      · next h => exact absurd h hnab
      · rfl
    rw [hl]
    exact Int.add_le_add (rectPower_ge_self a) (rectPower_ge_self b)

theorem cotClip_le_cMax (val cMax : Int) : cotClip val cMax <= cMax := by
  unfold cotClip
  split
  · next h => exact h
  · exact Int.le_refl cMax

theorem cotClip_le_val (val cMax : Int) : cotClip val cMax <= val := by
  unfold cotClip
  split
  · exact Int.le_refl val
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem cotClip_nonneg {val cMax : Int} (hv : 0 <= val) (hc : 0 <= cMax) :
    0 <= cotClip val cMax := by
  unfold cotClip
  split
  · exact hv
  · exact hc

theorem cotClip_mono {v1 v2 cMax : Int} (h : v1 <= v2) : cotClip v1 cMax <= cotClip v2 cMax := by
  unfold cotClip
  split
  · next h1 =>
    split
    · exact h
    · exact h1
  · next hn1 =>
    split
    · next h2 => exact absurd (Int.le_trans h h2) hn1
    · exact Int.le_refl cMax

theorem cotClip_idem (val cMax : Int) : cotClip (cotClip val cMax) cMax = cotClip val cMax := by
  cases (inferInstance : Decidable (val <= cMax)) with
  | isTrue h =>
    have h1 : cotClip val cMax = val := by
      unfold cotClip
      split
      · rfl
      · next hn => exact absurd h hn
    rw [h1, h1]
  | isFalse hn =>
    have h1 : cotClip val cMax = cMax := by
      unfold cotClip
      split
      · next h => exact absurd h hn
      · rfl
    have h2 : cotClip cMax cMax = cMax := by
      unfold cotClip
      split
      · rfl
      · next hn2 => exact absurd (Int.le_refl cMax) hn2
    rw [h1, h2]

theorem footSepSlack_nonneg {proj dMin : Int} (h : dMin <= proj) : 0 <= footSepSlack proj dMin :=
  Int.sub_nonneg_of_le h

theorem footSepSlack_mono {p1 p2 dMin : Int} (h : p1 <= p2) :
    footSepSlack p1 dMin <= footSepSlack p2 dMin :=
  Int.sub_le_sub_right h dMin

theorem footSepSlack_zero (d : Int) : footSepSlack d d = 0 := Int.sub_self d

theorem rectPower_sample_pos : rectPower 25 = 25 := rfl

theorem rectPower_sample_neg : rectPower (-8) = 0 := rfl

theorem cotClip_sample : cotClip 12 7 = 7 := rfl

theorem footSepSlack_sample : footSepSlack 10 3 = 7 := rfl

end HumanoidMorphologyCotBounds
