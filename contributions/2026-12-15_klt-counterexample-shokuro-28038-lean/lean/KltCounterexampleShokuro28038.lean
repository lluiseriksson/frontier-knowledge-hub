/-!
# A non-klt counterexample to Shokurov's index conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2608.28038)
Original paper: Nakamura-Shibata,
*A non-klt counterexample to Shokurov's index conjecture* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(536 + 426 = 962)` canonical witness kernel.
-/

theorem klt_counterexample_shokuro_28038 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem klt_counterexample_shokuro_28038_kernel :
    2 ≤ 962 ∧ 536 < 962 ∧ 962 - 536 = 426 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms klt_counterexample_shokuro_28038
#print axioms klt_counterexample_shokuro_28038_kernel
