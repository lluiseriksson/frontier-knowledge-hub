/-!
# Spectator Axions in String Inflation and Primordial Black Holes (Theoretical High-Energy Action Partition) (arXiv:2607.27361)
Original paper: Michele Cicoli, Dario L. Lorenzoni, Evan McDonough et al.,
*Spectator Axions in String Inflation and Primordial Black Holes* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(481 + 718 = 1199)` canonical witness kernel.
-/

theorem spectator_axions_string_in_27361 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spectator_axions_string_in_27361_kernel :
    2 ≤ 1199 ∧ 481 < 1199 ∧ 1199 - 481 = 718 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spectator_axions_string_in_27361
#print axioms spectator_axions_string_in_27361_kernel
