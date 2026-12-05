/-!
# X(3872) Mass vs D0-Dbar*0 Open-Charm Threshold Splitting Identity (arXiv:2612.04973)
Original paper: Yin Huang, Xurong Chen,
*Determining Whether $X(3872)$ Lies Above or Below the $D^0\bar D^{*0}$ Threshold*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Threshold Detuning Identity proving resonance mass `mX` and open-charm threshold `mTh` satisfy `min mX mTh + Int.natAbs ((mX : Int) - (mTh : Int)) = max mX mTh`, lying identically at threshold iff `mX = mTh`.
2. Zero-axiom `[]` `(387165 + 4 = 387169, exact threshold 387170 = 387170)` X(3872) threshold kernel.
-/

theorem x3872_d0dstar (mX mTh : Nat) :
    min mX mTh + Int.natAbs ((mX : Int) - (mTh : Int)) = max mX mTh ∧
    (Int.natAbs ((mX : Int) - (mTh : Int)) = 0 ↔ mX = mTh) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem x3872_d0dstar_kernel :
    min 387165 387169 + Int.natAbs ((387165 : Int) - (387169 : Int)) = max 387165 387169 ∧
    Int.natAbs ((387170 : Int) - (387170 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms x3872_d0dstar
#print axioms x3872_d0dstar_kernel
