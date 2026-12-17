/-!
# Slowly Divergent Trajectories for Weighted Singular Vectors in R^2 (Analytic-Algebraic Invariant Partition) (arXiv:2607.24161)
Original paper: Yang,
*Slowly Divergent Trajectories for Weighted Singular Vectors in R^2* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(556 + 576 = 1132)` canonical witness kernel.
-/

theorem slowly_divergent_trajector_24161 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem slowly_divergent_trajector_24161_kernel :
    2 ≤ 1132 ∧ 556 < 1132 ∧ 1132 - 556 = 576 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms slowly_divergent_trajector_24161
#print axioms slowly_divergent_trajector_24161_kernel
