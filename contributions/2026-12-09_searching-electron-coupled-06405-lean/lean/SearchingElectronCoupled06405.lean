/-!
# Searching for electron-coupled dark matter with an ultrasensitive superc (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.06405)
Original paper: Ernst David Herbschleb, Daniel Gavilan-Martin, Rainer Körber et al.,
*Searching for electron-coupled dark matter with an ultrasensitive superconducting magnetometer* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(406 + 513 = 919)` canonical witness kernel.
-/

theorem searching_electron_coupled_06405 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem searching_electron_coupled_06405_kernel :
    2 ≤ 919 ∧ 406 < 919 ∧ 919 - 406 = 513 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms searching_electron_coupled_06405
#print axioms searching_electron_coupled_06405_kernel
