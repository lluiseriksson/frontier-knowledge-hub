/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11488
  Akhtar, Roy & Gujar — Continuum-Armed Bandits under Holder Gap Drift
  (20 theorems, Init-only).
-/

namespace HolderBanditGapDriftRegret

def gapVal (muStar muX : Int) : Int := muStar - muX

def absDiff (a b : Int) : Int := if b <= a then a - b else b - a

def iwDiff (muBp muB : Int) : Int := muBp - muB

theorem gapVal_nonneg {muStar muX : Int} (h : muX <= muStar) : 0 <= gapVal muStar muX :=
  Int.sub_nonneg_of_le h

theorem gapVal_opt (muStar : Int) : gapVal muStar muStar = 0 := Int.sub_self muStar

theorem gapVal_anti_mu {muStar m1 m2 : Int} (h : m1 <= m2) :
    gapVal muStar m2 <= gapVal muStar m1 :=
  Int.sub_le_sub_left h muStar

theorem gapVal_mono_star {s1 s2 muX : Int} (h : s1 <= s2) :
    gapVal s1 muX <= gapVal s2 muX :=
  Int.sub_le_sub_right h muX

theorem gapVal_shift (muStar muX c : Int) :
    gapVal (muStar + c) (muX + c) = gapVal muStar muX :=
  Int.add_sub_add_right muStar c muX

theorem regret_add_step_nondec {reg g : Int} (hg : 0 <= g) :
    reg <= reg + g := by
  have ha := Int.add_le_add_left hg reg
  rw [Int.add_zero] at ha
  exact ha

theorem absDiff_nonneg (a b : Int) : 0 <= absDiff a b := by
  unfold absDiff
  split
  · next h => exact Int.sub_nonneg_of_le h
  · next hn => exact Int.sub_nonneg_of_le (Int.le_of_lt (Int.lt_of_not_ge hn))

theorem absDiff_zero (a : Int) : absDiff a a = 0 := by
  unfold absDiff
  split
  · exact Int.sub_self a
  · next hn => exact absurd (Int.le_refl a) hn

theorem absDiff_symm (a b : Int) : absDiff a b = absDiff b a := by
  unfold absDiff
  split
  · next h =>
    split
    · next h2 => rw [Int.le_antisymm h h2]
    · rfl
  · next hn =>
    split
    · rfl
    · next hn2 => exact absurd (Int.le_of_lt (Int.lt_of_not_ge hn)) hn2

theorem absDiff_sub_le {muStar muX gapMax : Int}
    (h1 : muStar - muX <= gapMax) (h2 : muX <= muStar) :
    absDiff muStar muX <= gapMax := by
  unfold absDiff
  split
  · exact h1
  · next hn => exact absurd h2 hn

theorem iwDiff_antisymm (a b : Int) : iwDiff a b = -(iwDiff b a) :=
  (Int.neg_sub b a).symm

theorem iwDiff_zero (a : Int) : iwDiff a a = 0 := Int.sub_self a

theorem iwDiff_shift (a b c : Int) : iwDiff (a + c) (b + c) = iwDiff a b :=
  Int.add_sub_add_right a c b

theorem iwDiff_telescope (a b c : Int) : iwDiff a b + iwDiff b c = iwDiff a c := by
  unfold iwDiff
  rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg b c, @Int.sub_eq_add_neg a c]
  rw [Int.add_assoc a (-b) (b + -c), <- Int.add_assoc (-b) b (-c), Int.add_left_neg, Int.zero_add]

theorem iwDiff_mono_left {a1 a2 b : Int} (h : a1 <= a2) : iwDiff a1 b <= iwDiff a2 b :=
  Int.sub_le_sub_right h b

theorem iwDiff_anti_right {a b1 b2 : Int} (h : b1 <= b2) : iwDiff a b2 <= iwDiff a b1 :=
  Int.sub_le_sub_left h a

theorem gap_le_absDiff {muStar muX : Int} (h : muX <= muStar) :
    gapVal muStar muX <= absDiff muStar muX := by
  unfold absDiff gapVal
  split
  · exact Int.le_refl _
  · next hn => exact absurd h hn

theorem gapVal_sample : gapVal 10 7 = 3 := rfl

theorem absDiff_sample : absDiff 3 8 = 5 := rfl

theorem iwDiff_sample : iwDiff 12 5 = 7 := rfl

end HolderBanditGapDriftRegret
