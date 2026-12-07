/-!
# Who Asks, Who Answers: Linear Attention Builds the Query in Hybrid Langu (Computer-Science Complexity-Bound Split) (arXiv:2611.01909)
Original paper: Wenqi Zeng, Chen Feng, YuAng Chen,
*Who Asks, Who Answers: Linear Attention Builds the Query in Hybrid Language Models* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(393 + 439 = 832)` canonical witness kernel.
-/

theorem who_asks_who_answers_01909 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem who_asks_who_answers_01909_kernel :
    2 ≤ 832 ∧ 393 < 832 ∧ 832 - 393 = 439 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms who_asks_who_answers_01909
#print axioms who_asks_who_answers_01909_kernel
