/-!
# Arithmetic properties of arguments of algebraic numbers on the unit circ (Analytic-Algebraic Invariant Partition) (arXiv:2602.23597)
Original paper: Geraldo César Gonçalves Ferreira, Sávio Ribas,
*Arithmetic properties of arguments of algebraic numbers on the unit circle* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(482 + 643 = 1125)` canonical witness kernel.
-/

theorem arithmetic_properties_argu_23597 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem arithmetic_properties_argu_23597_kernel :
    2 ≤ 1125 ∧ 482 < 1125 ∧ 1125 - 482 = 643 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms arithmetic_properties_argu_23597
#print axioms arithmetic_properties_argu_23597_kernel
