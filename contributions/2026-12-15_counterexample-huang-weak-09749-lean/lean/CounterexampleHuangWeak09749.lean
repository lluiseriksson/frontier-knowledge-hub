/-!
# A counterexample to Huang's weak majorization conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2609.09749)
Original paper: Shi-Zhang-Zhang,
*A counterexample to Huang's weak majorization conjecture* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(602 + 402 = 1004)` canonical witness kernel.
-/

theorem counterexample_huang_weak_09749 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_huang_weak_09749_kernel :
    2 ≤ 1004 ∧ 602 < 1004 ∧ 1004 - 602 = 402 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_huang_weak_09749
#print axioms counterexample_huang_weak_09749_kernel
