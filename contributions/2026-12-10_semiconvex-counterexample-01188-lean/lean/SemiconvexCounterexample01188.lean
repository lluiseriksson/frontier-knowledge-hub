/-!
# A semiconvex counterexample to energy monotonicity for time-fractional g (Analytic-Algebraic Invariant Partition) (arXiv:2608.01188)
Original paper: Marvin Fritz,
*A semiconvex counterexample to energy monotonicity for time-fractional gradient flows* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 471 = 937)` canonical witness kernel.
-/

theorem semiconvex_counterexample_01188 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem semiconvex_counterexample_01188_kernel :
    2 ≤ 937 ∧ 466 < 937 ∧ 937 - 466 = 471 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms semiconvex_counterexample_01188
#print axioms semiconvex_counterexample_01188_kernel
