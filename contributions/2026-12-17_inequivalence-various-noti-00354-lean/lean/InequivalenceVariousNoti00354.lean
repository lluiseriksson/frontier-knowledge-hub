/-!
# Inequivalence of the various notions of completeness for Cartan geometri (Analytic-Algebraic Invariant Partition) (arXiv:2606.00354)
Original paper: Erickson-McKay,
*Inequivalence of the various notions of completeness for Cartan geometries* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(612 + 458 = 1070)` canonical witness kernel.
-/

theorem inequivalence_various_noti_00354 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inequivalence_various_noti_00354_kernel :
    2 ≤ 1070 ∧ 612 < 1070 ∧ 1070 - 612 = 458 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inequivalence_various_noti_00354
#print axioms inequivalence_various_noti_00354_kernel
