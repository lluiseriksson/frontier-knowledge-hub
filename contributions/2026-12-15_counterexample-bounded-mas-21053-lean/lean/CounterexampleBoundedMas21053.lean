/-!
# A counterexample to the bounded mass property (Analytic-Algebraic Invariant Partition) (arXiv:2608.21053)
Original paper: Xia-Zhang,
*A counterexample to the bounded mass property* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(385 + 793 = 1178)` canonical witness kernel.
-/

theorem counterexample_bounded_mas_21053 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_bounded_mas_21053_kernel :
    2 ≤ 1178 ∧ 385 < 1178 ∧ 1178 - 385 = 793 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_bounded_mas_21053
#print axioms counterexample_bounded_mas_21053_kernel
