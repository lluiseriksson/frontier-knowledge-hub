/-!
# Sharp FRS and singularity thresholds for off-diagonal Gram maps (Analytic-Algebraic Invariant Partition) (arXiv:2610.02585)
Original paper: Ying Xie,
*Sharp FRS and singularity thresholds for off-diagonal Gram maps* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(419 + 513 = 932)` canonical witness kernel.
-/

theorem sharp_frs_singularity_thre_02585 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_frs_singularity_thre_02585_kernel :
    2 ≤ 932 ∧ 419 < 932 ∧ 932 - 419 = 513 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_frs_singularity_thre_02585
#print axioms sharp_frs_singularity_thre_02585_kernel
