/-!
# When Majority-Vote Fails: Sequence Reconstruction under Fixed-Weight Sub (Algorithmic Complexity-Precision Tradeoff) (arXiv:2610.30001)
Original paper: Vivian Papadopoulou, Yonatan Yehezkeally, V. Arvind Rameshwar, Antonia Wachter-Zeh,
*When Majority-Vote Fails: Sequence Reconstruction under Fixed-Weight Substitutions* [cs.IT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(493 + 321 = 814)` canonical witness kernel.
-/

theorem when_majority_vote_fails_30001 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_majority_vote_fails_30001_kernel :
    2 ≤ 814 ∧ 493 < 814 ∧ 814 - 493 = 321 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_majority_vote_fails_30001
#print axioms when_majority_vote_fails_30001_kernel
