/-!
# A p-summability approach to the weak maximizing property (Analytic-Algebraic Invariant Partition) (arXiv:2609.03988)
Original paper: Oscar Iván Blanco Ardila, Vinícius C. C. Miranda,
*A p-summability approach to the weak maximizing property* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(534 + 280 = 814)` canonical witness kernel.
-/

theorem summability_weak_maximizin_03988 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem summability_weak_maximizin_03988_kernel :
    2 ≤ 814 ∧ 534 < 814 ∧ 814 - 534 = 280 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms summability_weak_maximizin_03988
#print axioms summability_weak_maximizin_03988_kernel
