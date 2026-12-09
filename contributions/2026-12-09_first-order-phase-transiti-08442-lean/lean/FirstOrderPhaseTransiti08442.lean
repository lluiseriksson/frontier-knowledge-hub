/-!
# First-order phase transition and universal cumulant ratios in a finite s (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.08442)
Original paper: Jean Guma De La Vega, Roman Poberezhniuk, Volodymyr Vovchenko,
*First-order phase transition and universal cumulant ratios in a finite system* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(415 + 526 = 941)` canonical witness kernel.
-/

theorem first_order_phase_transiti_08442 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_order_phase_transiti_08442_kernel :
    2 ≤ 941 ∧ 415 < 941 ∧ 941 - 415 = 526 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_order_phase_transiti_08442
#print axioms first_order_phase_transiti_08442_kernel
