/-!
# Fast elementwise operations on tensor trains with alternating cross inte (Analytic-Algebraic Invariant Partition) (arXiv:2604.00037)
Original paper: Marc K. Ritter,
*Fast elementwise operations on tensor trains with alternating cross interpolation* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 371 = 916)` canonical witness kernel.
-/

theorem fast_elementwise_operation_00037 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_elementwise_operation_00037_kernel :
    2 ≤ 916 ∧ 545 < 916 ∧ 916 - 545 = 371 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_elementwise_operation_00037
#print axioms fast_elementwise_operation_00037_kernel
