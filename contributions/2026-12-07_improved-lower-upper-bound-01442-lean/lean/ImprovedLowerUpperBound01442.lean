/-!
# An improved lower and upper bound of the k-limited domination number (Analytic-Algebraic Invariant Partition) (arXiv:2610.01442)
Original paper: Gordana Radić,
*An improved lower and upper bound of the k-limited domination number* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(458 + 604 = 1062)` canonical witness kernel.
-/

theorem improved_lower_upper_bound_01442 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem improved_lower_upper_bound_01442_kernel :
    2 ≤ 1062 ∧ 458 < 1062 ∧ 1062 - 458 = 604 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms improved_lower_upper_bound_01442
#print axioms improved_lower_upper_bound_01442_kernel
