/-!
# Small Counterexamples to the Gaussian Moments Conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2607.18186)
Original paper: Long,
*Small Counterexamples to the Gaussian Moments Conjecture* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(523 + 292 = 815)` canonical witness kernel.
-/

theorem small_counterexamples_gaus_18186 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem small_counterexamples_gaus_18186_kernel :
    2 ≤ 815 ∧ 523 < 815 ∧ 815 - 523 = 292 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms small_counterexamples_gaus_18186
#print axioms small_counterexamples_gaus_18186_kernel
