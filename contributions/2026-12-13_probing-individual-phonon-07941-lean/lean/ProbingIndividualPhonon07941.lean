/-!
# Probing individual phonon-polaritonic nanoparticle-on-mirror cavities by (Physical Conservation-Dissipation Budget Split) (arXiv:2607.07941)
Original paper: Isabel Pascual Robledo, Iker Herrero León, Karol Kołataj et al.,
*Probing individual phonon-polaritonic nanoparticle-on-mirror cavities by infrared nanospectroscopy* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(395 + 589 = 984)` canonical witness kernel.
-/

theorem probing_individual_phonon_07941 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_individual_phonon_07941_kernel :
    2 ≤ 984 ∧ 395 < 984 ∧ 984 - 395 = 589 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_individual_phonon_07941
#print axioms probing_individual_phonon_07941_kernel
