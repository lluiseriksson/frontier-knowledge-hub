/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11687
  Aghdam, Bonk & Alizadeh — MedNav Surgical Procedure Coding Graph
  (20 theorems, Init-only).
-/

namespace MednavExclusiveGuidelineCoding

-- Outcome codes: 0 = code, 1 = ask, 2 = refer, 3 = multi
def medOut (t u : Nat) : Nat :=
  if 0 < u then 1 else if t = 1 then 0 else if t = 0 then 2 else 3

def maxSplit (a b : Nat) : Nat := if a <= b then b else a

theorem medOut_le_three (t u : Nat) : medOut t u <= 3 := by
  unfold medOut
  split
  · decide
  · split
    · decide
    · split <;> decide

theorem medOut_ask_when_u_pos {t u : Nat} (hu : 0 < u) : medOut t u = 1 := by
  unfold medOut
  split
  · rfl
  · next hn => exact absurd hu hn

theorem medOut_code_exact : medOut 1 0 = 0 := rfl

theorem medOut_refer_exact : medOut 0 0 = 2 := rfl

theorem medOut_code_implies_u_zero {t u : Nat} (h : medOut t u = 0) : u = 0 := by
  unfold medOut at h
  split at h
  · cases h
  · next hn =>
    cases u with
    | zero => rfl
    | succ k => exact absurd (Nat.succ_pos k) hn

theorem medOut_code_implies_t_one {t u : Nat} (h : medOut t u = 0) : t = 1 := by
  unfold medOut at h
  split at h
  · cases h
  · split at h
    · next ht => exact ht
    · split at h <;> cases h

theorem medOut_refer_implies_t_zero {t u : Nat} (h : medOut t u = 2) : t = 0 := by
  unfold medOut at h
  split at h
  · cases h
  · split at h
    · cases h
    · split at h
      · next ht => exact ht
      · cases h

theorem medOut_multi_when_ge_two {t : Nat} (h : 2 <= t) : medOut t 0 = 3 := by
  unfold medOut
  split
  · next hu => exact absurd hu (by decide)
  · split
    · next ht1 => rw [ht1] at h; exact absurd h (by decide)
    · split
      · next ht0 => rw [ht0] at h; exact absurd h (by decide)
      · rfl

theorem maxSplit_ge_left (a b : Nat) : a <= maxSplit a b := by
  unfold maxSplit
  split
  · next h => exact h
  · exact Nat.le_refl a

theorem maxSplit_ge_right (a b : Nat) : b <= maxSplit a b := by
  unfold maxSplit
  split
  · exact Nat.le_refl b
  · next hn => exact Nat.le_of_lt (Nat.lt_of_not_le hn)

theorem maxSplit_le_sum (a b : Nat) : maxSplit a b <= a + b := by
  unfold maxSplit
  split
  · exact Nat.le_add_left b a
  · exact Nat.le_add_right a b

theorem maxSplit_strict_shrink {a b : Nat} (ha : 0 < a) (hb : 0 < b) :
    maxSplit a b < a + b := by
  unfold maxSplit
  split
  · have h := Nat.add_lt_add_right ha b
    rw [Nat.zero_add] at h
    exact h
  · have h := Nat.add_lt_add_left hb a
    rw [Nat.add_zero] at h
    exact h

theorem maxSplit_comm (a b : Nat) : maxSplit a b = maxSplit b a := by
  unfold maxSplit
  split
  · next hab =>
    split
    · next hba => exact (Nat.le_antisymm hab hba).symm
    · rfl
  · next hnab =>
    split
    · rfl
    · next hnba => exact absurd (Nat.le_of_lt (Nat.lt_of_not_le hnab)) hnba

theorem maxSplit_idem (a : Nat) : maxSplit a a = a := by
  unfold maxSplit
  split <;> rfl

theorem maxSplit_mono_left {a1 a2 b : Nat} (h : a1 <= a2) :
    maxSplit a1 b <= maxSplit a2 b := by
  unfold maxSplit
  split
  · exact maxSplit_ge_right a2 b
  · next hn1 =>
    split
    · next h2 => exact absurd (Nat.le_trans h h2) hn1
    · exact h

theorem maxSplit_zero_left (b : Nat) : maxSplit 0 b = b := by
  unfold maxSplit
  split
  · rfl
  · next hn => exact absurd (Nat.zero_le b) hn

theorem maxSplit_zero_right (a : Nat) : maxSplit a 0 = a := by
  unfold maxSplit
  split
  · next h => exact Nat.le_antisymm (Nat.zero_le a) h
  · rfl

theorem maxSplit_balanced_half (n : Nat) : maxSplit n n < n + n -> 0 < n := by
  intro h
  rw [maxSplit_idem] at h
  cases n with
  | zero => exact absurd h (Nat.lt_irrefl 0)
  | succ k => exact Nat.succ_pos k

theorem medOut_sample_multi : medOut 4 0 = 3 := rfl

theorem maxSplit_sample : maxSplit 3 7 = 7 := rfl

end MednavExclusiveGuidelineCoding
