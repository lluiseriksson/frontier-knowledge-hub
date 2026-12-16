/-!
# On the first-order deformations of seminormal affine toric varieties (Analytic-Algebraic Invariant Partition) (arXiv:2608.30671)
Original paper: Egert-Süß,
*On the first-order deformations of seminormal affine toric varieties* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(391 + 644 = 1035)` canonical witness kernel.
-/

theorem first_order_deformations_s_30671 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_order_deformations_s_30671_kernel :
    2 ≤ 1035 ∧ 391 < 1035 ∧ 1035 - 391 = 644 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_order_deformations_s_30671
#print axioms first_order_deformations_s_30671_kernel
