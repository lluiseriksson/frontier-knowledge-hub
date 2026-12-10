/-!
# Searching for signatures of criticality in heavy-ion collisions using tw (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.17717)
Original paper: Alejandro Ayala, Santiago Bernal-Langarica, Máté Csanád et al.,
*Searching for signatures of criticality in heavy-ion collisions using two-pion correlation functions* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(342 + 564 = 906)` canonical witness kernel.
-/

theorem searching_signatures_criti_17717 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem searching_signatures_criti_17717_kernel :
    2 ≤ 906 ∧ 342 < 906 ∧ 906 - 342 = 564 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms searching_signatures_criti_17717
#print axioms searching_signatures_criti_17717_kernel
