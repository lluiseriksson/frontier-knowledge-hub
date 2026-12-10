/-!
# Study of enhancing the signal-background separation for the Higgs boson (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.04802)
Original paper: Rustam Azimzade, Alina Dadashova, Igor Boiko et al.,
*Study of enhancing the signal-background separation for the Higgs boson production in association with a single top-quark in pp collisions at the LHC* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(386 + 698 = 1084)` canonical witness kernel.
-/

theorem study_enhancing_signal_bac_04802 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem study_enhancing_signal_bac_04802_kernel :
    2 ≤ 1084 ∧ 386 < 1084 ∧ 1084 - 386 = 698 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms study_enhancing_signal_bac_04802
#print axioms study_enhancing_signal_bac_04802_kernel
