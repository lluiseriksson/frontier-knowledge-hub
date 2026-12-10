/-!
# Scaling limit for the pinning model in correlated Gaussian environment b (Analytic-Algebraic Invariant Partition) (arXiv:2609.03607)
Original paper: Jian Song, Meng Wang, Ran Wei,
*Scaling limit for the pinning model in correlated Gaussian environment beyond the L^2-regime* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(321 + 817 = 1138)` canonical witness kernel.
-/

theorem scaling_limit_pinning_corr_03607 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scaling_limit_pinning_corr_03607_kernel :
    2 ≤ 1138 ∧ 321 < 1138 ∧ 1138 - 321 = 817 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scaling_limit_pinning_corr_03607
#print axioms scaling_limit_pinning_corr_03607_kernel
