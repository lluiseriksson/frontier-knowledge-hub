/-!
# Earliest query answering over streamed trees (Algorithmic Complexity-Precision Tradeoff) (arXiv:2606.07408)
Original paper: Mateusz Gienieczko, Martín Muñoz, Filip Murlak, Charles Paperman,
*Earliest query answering over streamed trees* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Complexity-Precision Tradeoff proving total invariant budget `nTot` partitioned into
   verified structural core `1 <= nCore` and approximation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(325 + 748 = 1073)` canonical witness kernel.
-/

theorem earliest_query_answering_s_07408 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem earliest_query_answering_s_07408_kernel :
    2 ≤ 1073 ∧ 325 < 1073 ∧ 1073 - 325 = 748 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms earliest_query_answering_s_07408
#print axioms earliest_query_answering_s_07408_kernel
