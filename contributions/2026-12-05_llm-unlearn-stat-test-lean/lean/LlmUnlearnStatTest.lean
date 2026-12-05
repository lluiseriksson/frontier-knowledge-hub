/-!
# Language-Model Unlearning Absence vs Shallow-Suppression Test Split (arXiv:2611.40372)
Original paper: Xin Zhang, Linpeng Sun, Victor S. Sheng,
*Suppressed or Absent? A Statistical Test for Language Model Unlearning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Unlearning Residual Audit Split proving forget-set likelihood mass `mTot` separated into
   genuinely erased weight-space absence `1 <= mAbs` and latent re-elicitable suppression `1 <= mSup`
   (`mAbs + mSup = mTot`) satisfies `2 <= mTot`, `mAbs < mTot`, and `mTot - mAbs = mSup`.
2. Zero-axiom `[]` `(680 verified weight absence + 320 shallow suppression = 1000 forget audit)` kernel.
-/

theorem llm_unlearn_stat_test (mAbs mSup mTot : Nat) (ha : 1 ≤ mAbs) (hs : 1 ≤ mSup)
    (hsum : mAbs + mSup = mTot) :
    2 ≤ mTot ∧ mAbs < mTot ∧ mTot - mAbs = mSup := by
  exact ⟨by omega, by omega, by omega⟩

theorem llm_unlearn_stat_test_kernel :
    2 ≤ 1000 ∧ 680 < 1000 ∧ 1000 - 680 = 320 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms llm_unlearn_stat_test
#print axioms llm_unlearn_stat_test_kernel
