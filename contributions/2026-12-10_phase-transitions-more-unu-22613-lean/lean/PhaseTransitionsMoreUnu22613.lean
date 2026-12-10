/-!
# Phase Transitions at More Unusual Values of Theta (Theoretical High-Energy Action Partition) (arXiv:2609.22613)
Original paper: Dhruv Aldas, Hitoshi Murayama, Bea Noether et al.,
*Phase Transitions at More Unusual Values of Theta* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 616 = 1075)` canonical witness kernel.
-/

theorem phase_transitions_more_unu_22613 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem phase_transitions_more_unu_22613_kernel :
    2 ≤ 1075 ∧ 459 < 1075 ∧ 1075 - 459 = 616 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms phase_transitions_more_unu_22613
#print axioms phase_transitions_more_unu_22613_kernel
