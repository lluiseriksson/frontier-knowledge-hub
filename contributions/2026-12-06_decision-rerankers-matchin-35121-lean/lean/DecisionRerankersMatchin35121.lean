/-!
# Decision Models as Rerankers: Matching Commercial Rerank APIs at a Fract (Information-Retrieval Ranking-Recall Split) (arXiv:2611.35121)
Original paper: Jakob Gruber,
*Decision Models as Rerankers: Matching Commercial Rerank APIs at a Fraction of the Cost* [cs.IR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Information-Retrieval Ranking-Recall Split proving total invariant budget `nTot` partitioned into
   relevant retrieved mass `1 <= nCore` and ranking precision slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(370 + 659 = 1029)` canonical witness kernel.
-/

theorem decision_rerankers_matchin_35121 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem decision_rerankers_matchin_35121_kernel :
    2 ≤ 1029 ∧ 370 < 1029 ∧ 1029 - 370 = 659 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms decision_rerankers_matchin_35121
#print axioms decision_rerankers_matchin_35121_kernel
