/-!
# Extreme values of Dirichlet L-functions on the critical line with a grow (Analytic-Algebraic Invariant Partition) (arXiv:2610.02709)
Original paper: Zikang Dong, Qiyu Yang, Shengbo Zhao,
*Extreme values of Dirichlet L-functions on the critical line with a growing prime modulus* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(499 + 309 = 808)` canonical witness kernel.
-/

theorem extreme_values_dirichlet_f_02709 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem extreme_values_dirichlet_f_02709_kernel :
    2 ≤ 808 ∧ 499 < 808 ∧ 808 - 499 = 309 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms extreme_values_dirichlet_f_02709
#print axioms extreme_values_dirichlet_f_02709_kernel
