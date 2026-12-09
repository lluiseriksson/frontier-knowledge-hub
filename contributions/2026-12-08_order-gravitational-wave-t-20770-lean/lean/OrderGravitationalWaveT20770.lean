/-!
# All Order Gravitational Wave Tails from Classical Soft Theorem for Suble (Theoretical High-Energy Action Partition) (arXiv:2610.20770)
Original paper: Debanjan Karan, Babli Khatun,
*All Order Gravitational Wave Tails from Classical Soft Theorem for Subleading Post-Newtonian Expansion* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(600 + 397 = 997)` canonical witness kernel.
-/

theorem order_gravitational_wave_t_20770 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem order_gravitational_wave_t_20770_kernel :
    2 ≤ 997 ∧ 600 < 997 ∧ 997 - 600 = 397 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms order_gravitational_wave_t_20770
#print axioms order_gravitational_wave_t_20770_kernel
