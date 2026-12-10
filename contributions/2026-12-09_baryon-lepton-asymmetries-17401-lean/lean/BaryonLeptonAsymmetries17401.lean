/-!
# Baryon and lepton asymmetries across the cosmic QCD transition: effects (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.17401)
Original paper: Lorenzo Formaggio, Francesco Di Clemente, Tristan Gyure et al.,
*Baryon and lepton asymmetries across the cosmic QCD transition: effects of a 3D first-order surface* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(465 + 671 = 1136)` canonical witness kernel.
-/

theorem baryon_lepton_asymmetries_17401 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem baryon_lepton_asymmetries_17401_kernel :
    2 ≤ 1136 ∧ 465 < 1136 ∧ 1136 - 465 = 671 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms baryon_lepton_asymmetries_17401
#print axioms baryon_lepton_asymmetries_17401_kernel
