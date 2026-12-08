/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11650
  Webb, Amayo & Nemaangani — Real-Time Semantic Mapping for Agricultural Robots
  (20 theorems, Init-only).
-/

namespace AgriSemanticMappingMaxFusion

def maxFuse (m a : Int) : Int := if m <= a then a else m

def pinOffset (u c d : Int) : Int := (u - c) * d

def absDiff (a b : Int) : Int := if b <= a then a - b else b - a

theorem maxFuse_ge_left (m a : Int) : m <= maxFuse m a := by
  unfold maxFuse
  split
  · next h => exact h
  · exact Int.le_refl m

theorem maxFuse_ge_right (m a : Int) : a <= maxFuse m a := by
  unfold maxFuse
  split
  · exact Int.le_refl a
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem maxFuse_comm (m a : Int) : maxFuse m a = maxFuse a m := by
  unfold maxFuse
  split
  · next hma =>
    split
    · next ham => exact (Int.le_antisymm hma ham).symm
    · rfl
  · next hnma =>
    split
    · rfl
    · next hnam => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hnma)) hnam

theorem maxFuse_idem (m : Int) : maxFuse m m = m := by
  unfold maxFuse
  split <;> rfl

theorem maxFuse_mono_left {m1 m2 a : Int} (h : m1 <= m2) :
    maxFuse m1 a <= maxFuse m2 a := by
  unfold maxFuse
  split
  · exact maxFuse_ge_right m2 a
  · next hn1 =>
    split
    · next h2 => exact absurd (Int.le_trans h h2) hn1
    · exact h

theorem maxFuse_mono_right {m a1 a2 : Int} (h : a1 <= a2) :
    maxFuse m a1 <= maxFuse m a2 := by
  rw [maxFuse_comm m a1, maxFuse_comm m a2]
  exact maxFuse_mono_left h

theorem pinOffset_principal (c d : Int) : pinOffset c c d = 0 := by
  unfold pinOffset
  rw [Int.sub_self c, Int.zero_mul]

theorem pinOffset_zero_depth (u c : Int) : pinOffset u c 0 = 0 :=
  Int.mul_zero (u - c)

theorem pinOffset_nonneg {u c d : Int} (hu : c <= u) (hd : 0 <= d) :
    0 <= pinOffset u c d :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hu) hd

theorem pinOffset_mono_d {u c d1 d2 : Int} (hu : c <= u) (hd : d1 <= d2) :
    pinOffset u c d1 <= pinOffset u c d2 :=
  Int.mul_le_mul_of_nonneg_left hd (Int.sub_nonneg_of_le hu)

theorem absDiff_self (a : Int) : absDiff a a = 0 := by
  unfold absDiff
  split
  · exact Int.sub_self a
  · next hn => exact absurd (Int.le_refl a) hn

theorem absDiff_nonneg (a b : Int) : 0 <= absDiff a b := by
  unfold absDiff
  split
  · next h => exact Int.sub_nonneg_of_le h
  · next hn => exact Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn))

theorem absDiff_symm (a b : Int) : absDiff a b = absDiff b a := by
  unfold absDiff
  split
  · next hba =>
    split
    · next hab => rw [Int.le_antisymm hab hba]
    · rfl
  · next hnba =>
    split
    · rfl
    · next hnab => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hnba)) hnab

theorem absDiff_zero_iff (a b : Int) (h : absDiff a b = 0) : a = b := by
  unfold absDiff at h
  split at h
  · next hba => exact Int.le_antisymm (Int.le_of_sub_nonpos (Int.le_of_eq h)) hba
  · next hnba => exact absurd (Int.le_of_sub_nonpos (Int.le_of_eq h)) hnba

theorem absDiff_shift (a b s : Int) : absDiff (a + s) (b + s) = absDiff a b := by
  unfold absDiff
  split
  · next hs =>
    have hba : b <= a := Int.le_of_add_le_add_right hs
    split
    · exact Int.add_sub_add_right a s b
    · next hn => exact absurd hba hn
  · next hns =>
    have hnba : ¬(b <= a) := fun hba => hns (Int.add_le_add_right hba s)
    split
    · next h => exact absurd h hnba
    · exact Int.add_sub_add_right b s a

theorem maxFuse_assoc_3_ge1 (a b c : Int) : a <= maxFuse (maxFuse a b) c :=
  Int.le_trans (maxFuse_ge_left a b) (maxFuse_ge_left (maxFuse a b) c)

theorem maxFuse_assoc_3_ge3 (a b c : Int) : c <= maxFuse (maxFuse a b) c :=
  maxFuse_ge_right (maxFuse a b) c

theorem maxFuse_sample : maxFuse 2 5 = 5 := rfl

theorem pinOffset_sample : pinOffset 340 320 5 = 100 := rfl

theorem absDiff_sample : absDiff 3 8 = 5 := rfl

end AgriSemanticMappingMaxFusion
