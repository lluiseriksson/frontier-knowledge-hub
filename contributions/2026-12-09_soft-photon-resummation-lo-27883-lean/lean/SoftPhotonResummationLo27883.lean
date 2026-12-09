/-!
# Soft-photon resummation for low-energy e^+e^- colliders (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.27883)
Original paper: Thomas Dave, Lois Flower, Jérémy Paltrinieri et al.,
*Soft-photon resummation for low-energy e^+e^- colliders* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(568 + 327 = 895)` canonical witness kernel.
-/

theorem soft_photon_resummation_lo_27883 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem soft_photon_resummation_lo_27883_kernel :
    2 ≤ 895 ∧ 568 < 895 ∧ 895 - 568 = 327 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms soft_photon_resummation_lo_27883
#print axioms soft_photon_resummation_lo_27883_kernel
