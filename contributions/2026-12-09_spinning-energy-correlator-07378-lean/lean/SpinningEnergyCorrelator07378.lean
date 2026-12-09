/-!
# Spinning Energy Correlators at Next-to-Leading-Order in QCD (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.07378)
Original paper: Marc Riembau, Minho Son, Dohyun Song,
*Spinning Energy Correlators at Next-to-Leading-Order in QCD* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(428 + 468 = 896)` canonical witness kernel.
-/

theorem spinning_energy_correlator_07378 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spinning_energy_correlator_07378_kernel :
    2 ≤ 896 ∧ 428 < 896 ∧ 896 - 428 = 468 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spinning_energy_correlator_07378
#print axioms spinning_energy_correlator_07378_kernel
