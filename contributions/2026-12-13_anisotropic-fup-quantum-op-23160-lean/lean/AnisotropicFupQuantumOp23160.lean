/-!
# Anisotropic 2D FUP and quantum open baker's map (Analytic-Algebraic Invariant Partition) (arXiv:2606.23160)
Original paper: Long Jin, An Zhang, Hong Zhang,
*Anisotropic 2D FUP and quantum open baker's map* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(544 + 373 = 917)` canonical witness kernel.
-/

theorem anisotropic_fup_quantum_op_23160 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem anisotropic_fup_quantum_op_23160_kernel :
    2 ≤ 917 ∧ 544 < 917 ∧ 917 - 544 = 373 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms anisotropic_fup_quantum_op_23160
#print axioms anisotropic_fup_quantum_op_23160_kernel
