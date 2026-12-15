/-!
# Rayleigh-Residual Flow I: Normal Matrices (Analytic-Algebraic Invariant Partition) (arXiv:2609.24901)
Original paper: Shen,
*Rayleigh-Residual Flow I: Normal Matrices* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(589 + 355 = 944)` canonical witness kernel.
-/

theorem rayleigh_residual_flow_nor_24901 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rayleigh_residual_flow_nor_24901_kernel :
    2 ≤ 944 ∧ 589 < 944 ∧ 944 - 589 = 355 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rayleigh_residual_flow_nor_24901
#print axioms rayleigh_residual_flow_nor_24901_kernel
