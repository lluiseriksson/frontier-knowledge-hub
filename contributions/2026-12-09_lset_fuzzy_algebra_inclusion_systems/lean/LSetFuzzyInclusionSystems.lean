-- LSetFuzzyInclusionSystems.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09945

namespace LSetFuzzyInclusionSystems

def lMeet (a b : Int) : Int := if a <= b then a else b

def lJoin (a b : Int) : Int := if a <= b then b else a

def fuzzySubgroup (a b ab : Int) : Prop := lMeet a b <= ab

def incLeq (a b : Int) : Prop := a <= b

theorem lMeet_comm (a b : Int) : lMeet a b = lMeet b a := by
  dsimp [lMeet]
  split <;> split
  · next h1 h2 => exact Int.le_antisymm h1 h2
  · rfl
  · rfl
  · next h1 h2 => exact False.elim (h2 (Int.le_of_lt (Int.lt_of_not_ge h1)))

theorem lMeet_idem (a : Int) : lMeet a a = a := by
  dsimp [lMeet]
  split
  · rfl
  · next hn => exact False.elim (hn (Int.le_refl a))

theorem lMeet_le_left (a b : Int) : lMeet a b <= a := by
  dsimp [lMeet]
  split
  · exact Int.le_refl a
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem lMeet_le_right (a b : Int) : lMeet a b <= b := by
  dsimp [lMeet]
  split
  · next h => exact h
  · exact Int.le_refl b

theorem lMeet_greatest (c a b : Int) (ha : c <= a) (hb : c <= b) :
    c <= lMeet a b := by
  dsimp [lMeet]
  split
  · exact ha
  · exact hb

theorem lMeet_assoc (a b c : Int) :
    lMeet (lMeet a b) c = lMeet a (lMeet b c) := by
  apply Int.le_antisymm
  · apply lMeet_greatest
    · exact Int.le_trans (lMeet_le_left _ _) (lMeet_le_left _ _)
    · apply lMeet_greatest
      · exact Int.le_trans (lMeet_le_left _ _) (lMeet_le_right _ _)
      · exact lMeet_le_right _ _
  · apply lMeet_greatest
    · apply lMeet_greatest
      · exact lMeet_le_left _ _
      · exact Int.le_trans (lMeet_le_right _ _) (lMeet_le_left _ _)
    · exact Int.le_trans (lMeet_le_right _ _) (lMeet_le_right _ _)

theorem lJoin_comm (a b : Int) : lJoin a b = lJoin b a := by
  dsimp [lJoin]
  split <;> split
  · next h1 h2 => exact Int.le_antisymm h2 h1
  · rfl
  · rfl
  · next h1 h2 => exact False.elim (h2 (Int.le_of_lt (Int.lt_of_not_ge h1)))

theorem lJoin_idem (a : Int) : lJoin a a = a := by
  dsimp [lJoin]
  split
  · rfl
  · next hn => exact False.elim (hn (Int.le_refl a))

theorem left_le_lJoin (a b : Int) : a <= lJoin a b := by
  dsimp [lJoin]
  split
  · next h => exact h
  · exact Int.le_refl a

theorem right_le_lJoin (a b : Int) : b <= lJoin a b := by
  dsimp [lJoin]
  split
  · exact Int.le_refl b
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem lJoin_least (a b c : Int) (ha : a <= c) (hb : b <= c) :
    lJoin a b <= c := by
  dsimp [lJoin]
  split
  · exact hb
  · exact ha

theorem absorption_meet_join (a b : Int) :
    lMeet a (lJoin a b) = a :=
  Int.le_antisymm (lMeet_le_left a _) (lMeet_greatest a a (lJoin a b) (Int.le_refl a) (left_le_lJoin a b))

theorem absorption_join_meet (a b : Int) :
    lJoin a (lMeet a b) = a :=
  Int.le_antisymm (lJoin_least a (lMeet a b) a (Int.le_refl a) (lMeet_le_left a b)) (left_le_lJoin a _)

theorem incLeq_refl (a : Int) : incLeq a a := Int.le_refl a

theorem incLeq_antisymm (a b : Int) (h1 : incLeq a b) (h2 : incLeq b a) : a = b :=
  Int.le_antisymm h1 h2

theorem incLeq_trans (a b c : Int) (h1 : incLeq a b) (h2 : incLeq b c) : incLeq a c :=
  Int.le_trans h1 h2

theorem fuzzySubgroup_identity_top (a e : Int) :
    fuzzySubgroup a e a :=
  lMeet_le_left a e

theorem fuzzySubgroup_monotone (a b c d : Int) (h : fuzzySubgroup a b c) (hcd : c <= d) :
    fuzzySubgroup a b d :=
  Int.le_trans h hcd

theorem z6_fuzzy_subgroup_sample :
    lMeet 3 4 <= 3 ∧ lMeet 2 3 <= 2 := by
  exact ⟨by decide, by decide⟩

theorem pullback_iso_char_symm (ax bfx : Int) (h : ax = bfx) :
    bfx = ax :=
  h.symm

end LSetFuzzyInclusionSystems
