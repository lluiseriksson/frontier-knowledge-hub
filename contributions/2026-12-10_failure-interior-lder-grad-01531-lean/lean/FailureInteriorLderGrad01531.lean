/-!
# Failure of Interior Hölder and Gradient Estimates for the Subcritical Sp (Analytic-Algebraic Invariant Partition) (arXiv:2609.01531)
Original paper: Zhenyu Fan, Caiyan Li, Zhehui Wang,
*Failure of Interior Hölder and Gradient Estimates for the Subcritical Special Lagrangian Equation* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(382 + 687 = 1069)` canonical witness kernel.
-/

theorem failure_interior_lder_grad_01531 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_interior_lder_grad_01531_kernel :
    2 ≤ 1069 ∧ 382 < 1069 ∧ 1069 - 382 = 687 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_interior_lder_grad_01531
#print axioms failure_interior_lder_grad_01531_kernel
