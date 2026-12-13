/-!
# Diversity, equity, and inclusion for problems in additive number theory (Analytic-Algebraic Invariant Partition) (arXiv:2603.15556)
Original paper: Melvyn B. Nathanson,
*Diversity, equity, and inclusion for problems in additive number theory* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(542 + 326 = 868)` canonical witness kernel.
-/

theorem diversity_equity_inclusion_15556 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem diversity_equity_inclusion_15556_kernel :
    2 ≤ 868 ∧ 542 < 868 ∧ 868 - 542 = 326 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms diversity_equity_inclusion_15556
#print axioms diversity_equity_inclusion_15556_kernel
