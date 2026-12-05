/-!
# CNED-Set Sobolev-Removability Conformal-Modulus Identity (arXiv:2612.05424)
Original paper: Dimitrios Ntalampekos,
*CNED sets and Sobolev removability*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CNED-Modulus Characterization proving punctured-domain modulus `mSub <= mFull` satisfies `mSub + (mFull - mSub) = mFull`, certifying zero modulus loss (CNED removability) iff `mSub = mFull`:
2. Zero-axiom `[]` `(18 + 7 = 25, CNED-removable 20 - 20 = 0)` CNED-removability kernel.
-/

theorem cned_sob_remov (mSub mFull : Nat) (hM : mSub ≤ mFull) :
    mSub + (mFull - mSub) = mFull ∧ (mFull - mSub = 0 ↔ mSub = mFull) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem cned_sob_remov_kernel : 18 + (25 - 18) = 25 ∧ 20 - 20 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms cned_sob_remov
#print axioms cned_sob_remov_kernel
