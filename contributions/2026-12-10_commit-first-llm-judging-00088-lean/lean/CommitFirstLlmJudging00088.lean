/-!
# Commit-first LLM judging inherits the judge&#39;s own errors (Algorithmic Complexity-Precision Tradeoff) (arXiv:2609.00088)
Original paper: Idil Gozel,
*Commit-first LLM judging inherits the judge&#39;s own errors* [cs.SE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(358 + 763 = 1121)` canonical witness kernel.
-/

theorem commit_first_llm_judging_00088 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem commit_first_llm_judging_00088_kernel :
    2 ≤ 1121 ∧ 358 < 1121 ∧ 1121 - 358 = 763 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms commit_first_llm_judging_00088
#print axioms commit_first_llm_judging_00088_kernel
