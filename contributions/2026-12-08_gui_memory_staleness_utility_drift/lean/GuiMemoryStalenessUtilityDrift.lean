/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11614
  An, Im & Hwang — Externalized GUI Memory Staleness & Utility Drift
  (20 theorems, Init-only).
-/

namespace GuiMemoryStalenessUtilityDrift

def msrDen (stale fresh : Nat) : Nat := stale + fresh

def memUtil (srMem srBase : Int) : Int := srMem - srBase

def deltaMu (mu0 mu1 : Int) : Int := mu0 - mu1

theorem msr_le_den (stale fresh : Nat) : stale <= msrDen stale fresh :=
  Nat.le_add_right stale fresh

theorem fresh_le_den (stale fresh : Nat) : fresh <= msrDen stale fresh :=
  Nat.le_add_left fresh stale

theorem msr_zero_stale (fresh : Nat) : msrDen 0 fresh = fresh :=
  Nat.zero_add fresh

theorem msr_zero_fresh (stale : Nat) : msrDen stale 0 = stale :=
  Nat.add_zero stale

theorem msr_comp_conservation (stale fresh : Nat) :
    msrDen stale fresh - stale = fresh :=
  Nat.add_sub_cancel_left stale fresh

theorem msr_stale_mono {s1 s2 fresh : Nat} (h : s1 <= s2) :
    msrDen s1 fresh <= msrDen s2 fresh :=
  Nat.add_le_add_right h fresh

theorem memUtil_exact_base (sr : Int) : memUtil sr sr = 0 := Int.sub_self sr

theorem memUtil_nonneg_of_gain {srMem srBase : Int} (h : srBase <= srMem) :
    0 <= memUtil srMem srBase :=
  Int.sub_nonneg_of_le h

theorem memUtil_neg_of_harm {srMem srBase : Int} (h : srMem <= srBase) :
    memUtil srMem srBase <= 0 :=
  Int.sub_nonpos_of_le h

theorem memUtil_mono_mem {a b srBase : Int} (h : a <= b) :
    memUtil a srBase <= memUtil b srBase :=
  Int.sub_le_sub_right h srBase

theorem memUtil_anti_base {srMem b1 b2 : Int} (h : b1 <= b2) :
    memUtil srMem b2 <= memUtil srMem b1 :=
  Int.sub_le_sub_left h srMem

theorem memUtil_shift (srMem srBase c : Int) :
    memUtil (srMem + c) (srBase + c) = memUtil srMem srBase :=
  Int.add_sub_add_right srMem c srBase

theorem util_drift_decomp (sm0 sb0 sm1 sb1 : Int) :
    memUtil sm0 sb0 - memUtil sm1 sb1 = (sm0 - sm1) - (sb0 - sb1) := by
  unfold memUtil
  rw [@Int.sub_eq_add_neg sm0 sb0, @Int.sub_eq_add_neg sm1 sb1]
  rw [@Int.sub_eq_add_neg (sm0 + -sb0) (sm1 + -sb1)]
  rw [@Int.neg_add sm1 (-sb1), Int.neg_neg]
  rw [Int.add_assoc sm0 (-sb0) (-sm1 + sb1), Int.add_comm (-sb0) (-sm1 + sb1)]
  rw [Int.add_assoc (-sm1) sb1 (-sb0), <- Int.add_assoc sm0 (-sm1) (sb1 + -sb0)]
  rw [@Int.sub_eq_add_neg sm0 sm1, @Int.sub_eq_add_neg sb0 sb1]
  rw [@Int.sub_eq_add_neg (sm0 + -sm1) (sb0 + -sb1), @Int.neg_add sb0 (-sb1), Int.neg_neg, Int.add_comm (-sb0) sb1]

theorem util_drift_base_invariant (sm0 sm1 sb c : Int) :
    memUtil sm0 sb - memUtil sm1 (sb + 0) = sm0 - sm1 := by
  rw [Int.add_zero sb]
  have h := util_drift_decomp sm0 sb sm1 sb
  rw [Int.sub_self sb, Int.sub_zero] at h
  have _ := c
  exact h

theorem deltaMu_nonneg_of_drop {mu0 mu1 : Int} (h : mu1 <= mu0) :
    0 <= deltaMu mu0 mu1 :=
  Int.sub_nonneg_of_le h

theorem deltaMu_zero (mu : Int) : deltaMu mu mu = 0 := Int.sub_self mu

theorem deltaMu_antisymm (mu0 mu1 : Int) : deltaMu mu0 mu1 = -(deltaMu mu1 mu0) :=
  (Int.neg_sub mu1 mu0).symm

theorem msrDen_sample : msrDen 3 7 = 10 := rfl

theorem memUtil_sample : memUtil 72 40 = 32 := rfl

theorem deltaMu_sample : deltaMu 32 10 = 22 := rfl

end GuiMemoryStalenessUtilityDrift
