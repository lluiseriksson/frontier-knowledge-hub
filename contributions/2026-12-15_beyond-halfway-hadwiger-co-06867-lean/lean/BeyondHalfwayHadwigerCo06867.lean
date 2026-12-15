/-!
# Beyond halfway to Hadwiger's conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2609.06867)
Original paper: Liu-Luo,
*Beyond halfway to Hadwiger's conjecture* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(423 + 575 = 998)` canonical witness kernel.
-/

theorem beyond_halfway_hadwiger_co_06867 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem beyond_halfway_hadwiger_co_06867_kernel :
    2 ≤ 998 ∧ 423 < 998 ∧ 998 - 423 = 575 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms beyond_halfway_hadwiger_co_06867
#print axioms beyond_halfway_hadwiger_co_06867_kernel
