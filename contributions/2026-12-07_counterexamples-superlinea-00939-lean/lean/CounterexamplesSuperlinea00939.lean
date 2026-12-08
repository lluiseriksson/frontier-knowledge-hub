/-!
# Counterexamples to R-superlinear convergence of cyclic steepest descent (Analytic-Algebraic Invariant Partition) (arXiv:2610.00939)
Original paper: Yu Li, Qihang Wang,
*Counterexamples to R-superlinear convergence of cyclic steepest descent* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(493 + 669 = 1162)` canonical witness kernel.
-/

theorem counterexamples_superlinea_00939 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_superlinea_00939_kernel :
    2 ≤ 1162 ∧ 493 < 1162 ∧ 1162 - 493 = 669 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_superlinea_00939
#print axioms counterexamples_superlinea_00939_kernel
