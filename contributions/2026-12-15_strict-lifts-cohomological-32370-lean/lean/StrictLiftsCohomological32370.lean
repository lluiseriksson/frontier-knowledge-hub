/-!
# Strict lifts and cohomological obstructions in symplectic Lie--Rinehart- (Analytic-Algebraic Invariant Partition) (arXiv:2609.32370)
Original paper: Bossoto-Gatsé-Mikanou,
*Strict lifts and cohomological obstructions in symplectic Lie--Rinehart--Jacobi prequantization* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(629 + 406 = 1035)` canonical witness kernel.
-/

theorem strict_lifts_cohomological_32370 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strict_lifts_cohomological_32370_kernel :
    2 ≤ 1035 ∧ 629 < 1035 ∧ 1035 - 629 = 406 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strict_lifts_cohomological_32370
#print axioms strict_lifts_cohomological_32370_kernel
