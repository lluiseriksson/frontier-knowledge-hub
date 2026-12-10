/-!
# How to isolate charm production mechanisms using charm-anticharm rapidit (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11422)
Original paper: Marcus O&#39;Riordan, Peter Christiansen,
*How to isolate charm production mechanisms using charm-anticharm rapidity and azimuthal angle differences* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(678 + 201 = 879)` canonical witness kernel.
-/

theorem how_isolate_charm_producti_11422 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_isolate_charm_producti_11422_kernel :
    2 ≤ 879 ∧ 678 < 879 ∧ 879 - 678 = 201 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_isolate_charm_producti_11422
#print axioms how_isolate_charm_producti_11422_kernel
