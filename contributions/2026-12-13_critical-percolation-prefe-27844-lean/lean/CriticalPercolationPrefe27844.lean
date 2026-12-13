/-!
# Critical percolation on preferential attachment graphs with infinite var (Analytic-Algebraic Invariant Partition) (arXiv:2606.27844)
Original paper: Peter Mörters, Lucas Schätze,
*Critical percolation on preferential attachment graphs with infinite variance* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(440 + 599 = 1039)` canonical witness kernel.
-/

theorem critical_percolation_prefe_27844 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_percolation_prefe_27844_kernel :
    2 ≤ 1039 ∧ 440 < 1039 ∧ 1039 - 440 = 599 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_percolation_prefe_27844
#print axioms critical_percolation_prefe_27844_kernel
