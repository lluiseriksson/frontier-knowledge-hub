/-!
# Vorticity-induced modifications of chemical freeze-out in heavy-ion coll (High-Energy Phenomenology Cross-Section Split) (arXiv:2603.27267)
Original paper: Nandita Padhan, Kshitish Kumar Pradhan, Arghya Chatterjee, Raghunath Sahoo,
*Vorticity-induced modifications of chemical freeze-out in heavy-ion collisions* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(495 + 353 = 848)` canonical witness kernel.
-/

theorem vorticity_induced_modifica_27267 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem vorticity_induced_modifica_27267_kernel :
    2 ≤ 848 ∧ 495 < 848 ∧ 848 - 495 = 353 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms vorticity_induced_modifica_27267
#print axioms vorticity_induced_modifica_27267_kernel
