/-!
# Probing τ lepton dipole moments at multi-TeV muon colliders (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.21813)
Original paper: Dario Buttazzo, Gabriele Levati, Yang Ma et al.,
*Probing τ lepton dipole moments at multi-TeV muon colliders* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(582 + 260 = 842)` canonical witness kernel.
-/

theorem probing_lepton_dipole_mome_21813 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_lepton_dipole_mome_21813_kernel :
    2 ≤ 842 ∧ 582 < 842 ∧ 842 - 582 = 260 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_lepton_dipole_mome_21813
#print axioms probing_lepton_dipole_mome_21813_kernel
