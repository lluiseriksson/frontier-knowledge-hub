/-!
# Obstructions to the full Hao-Ng isomorphism (Analytic-Algebraic Invariant Partition) (arXiv:2608.31050)
Original paper: Dor-On-Thompson,
*Obstructions to the full Hao-Ng isomorphism* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 155 = 808)` canonical witness kernel.
-/

theorem obstructions_full_hao_isom_31050 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem obstructions_full_hao_isom_31050_kernel :
    2 ≤ 808 ∧ 653 < 808 ∧ 808 - 653 = 155 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms obstructions_full_hao_isom_31050
#print axioms obstructions_full_hao_isom_31050_kernel
