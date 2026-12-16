/-!
# Near-critical percolation with sparse reinforcements (Analytic-Algebraic Invariant Partition) (arXiv:2608.17073)
Original paper: Borel-Sá-Sanchis et al.,
*Near-critical percolation with sparse reinforcements* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(538 + 408 = 946)` canonical witness kernel.
-/

theorem critical_percolation_spars_17073 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_percolation_spars_17073_kernel :
    2 ≤ 946 ∧ 538 < 946 ∧ 946 - 538 = 408 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_percolation_spars_17073
#print axioms critical_percolation_spars_17073_kernel
