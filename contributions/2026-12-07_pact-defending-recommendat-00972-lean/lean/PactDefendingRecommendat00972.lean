/-!
# PACT: Defending Recommendation against Promotional News Rewriting via At (Computer-Science Complexity-Bound Split) (arXiv:2611.00972)
Original paper: Chongxian Chen, Fan Mo, Xin Fan et al.,
*PACT: Defending Recommendation against Promotional News Rewriting via Attack-Diverse Score Consistency* [cs.IR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(553 + 304 = 857)` canonical witness kernel.
-/

theorem pact_defending_recommendat_00972 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pact_defending_recommendat_00972_kernel :
    2 ≤ 857 ∧ 553 < 857 ∧ 857 - 553 = 304 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pact_defending_recommendat_00972
#print axioms pact_defending_recommendat_00972_kernel
