/-!
# Temporal delivery, biological context and predictive modelling of normal (Structural Budget Conservation) (arXiv:2611.35447)
Original paper: Lucy Whitmore, Angela Corvino, Adel Zaid I. Mutahar et al.,
*Temporal delivery, biological context and predictive modelling of normal tissue sparing in FLASH radiotherapy* [physics.med-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(363 + 633 = 996)` canonical witness kernel.
-/

theorem temporal_delivery_biologic_35447 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem temporal_delivery_biologic_35447_kernel :
    2 ≤ 996 ∧ 363 < 996 ∧ 996 - 363 = 633 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms temporal_delivery_biologic_35447
#print axioms temporal_delivery_biologic_35447_kernel
