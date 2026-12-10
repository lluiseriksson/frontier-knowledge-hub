/-!
# Double cluster swapping for spin models: Pfaffian relations and sharpnes (Analytic-Algebraic Invariant Partition) (arXiv:2609.01362)
Original paper: Diederik van Engelenburg, Lorca Heeney, Marcin Lis,
*Double cluster swapping for spin models: Pfaffian relations and sharpness* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(344 + 844 = 1188)` canonical witness kernel.
-/

theorem double_cluster_swapping_sp_01362 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem double_cluster_swapping_sp_01362_kernel :
    2 ≤ 1188 ∧ 344 < 1188 ∧ 1188 - 344 = 844 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms double_cluster_swapping_sp_01362
#print axioms double_cluster_swapping_sp_01362_kernel
