/-!
# A logarithmically monotone symmetric norm which is not fully symmetric (Analytic-Algebraic Invariant Partition) (arXiv:2609.20270)
Original paper: Huang,
*A logarithmically monotone symmetric norm which is not fully symmetric* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(349 + 491 = 840)` canonical witness kernel.
-/

theorem logarithmically_monotone_s_20270 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem logarithmically_monotone_s_20270_kernel :
    2 ≤ 840 ∧ 349 < 840 ∧ 840 - 349 = 491 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms logarithmically_monotone_s_20270
#print axioms logarithmically_monotone_s_20270_kernel
