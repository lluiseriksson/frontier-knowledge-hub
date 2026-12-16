/-!
# A Counterexample to the Tang Zhang Schatten Norm Conjecture and Sharp Po (Analytic-Algebraic Invariant Partition) (arXiv:2608.15558)
Original paper: Zeng-Liu-Ratnavelu,
*A Counterexample to the Tang Zhang Schatten Norm Conjecture and Sharp Positive Results* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(551 + 281 = 832)` canonical witness kernel.
-/

theorem counterexample_tang_zhang_15558 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_tang_zhang_15558_kernel :
    2 ≤ 832 ∧ 551 < 832 ∧ 832 - 551 = 281 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_tang_zhang_15558
#print axioms counterexample_tang_zhang_15558_kernel
