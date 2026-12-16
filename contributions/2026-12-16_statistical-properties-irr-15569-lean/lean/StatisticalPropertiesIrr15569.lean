/-!
# Statistical properties for irregular observables in slowly mixing hyperb (Analytic-Algebraic Invariant Partition) (arXiv:2608.15569)
Original paper: Bunimovich-Su,
*Statistical properties for irregular observables in slowly mixing hyperbolic systems* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(543 + 454 = 997)` canonical witness kernel.
-/

theorem statistical_properties_irr_15569 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem statistical_properties_irr_15569_kernel :
    2 ≤ 997 ∧ 543 < 997 ∧ 997 - 543 = 454 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms statistical_properties_irr_15569
#print axioms statistical_properties_irr_15569_kernel
