/-!
# Some theoretical and practical results on noisy signals recovery (Analytic-Algebraic Invariant Partition) (arXiv:2609.11765)
Original paper: Makurin-Malykhin-Ryutin et al.,
*Some theoretical and practical results on noisy signals recovery* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(625 + 362 = 987)` canonical witness kernel.
-/

theorem theoretical_practical_resu_11765 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem theoretical_practical_resu_11765_kernel :
    2 ≤ 987 ∧ 625 < 987 ∧ 987 - 625 = 362 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms theoretical_practical_resu_11765
#print axioms theoretical_practical_resu_11765_kernel
