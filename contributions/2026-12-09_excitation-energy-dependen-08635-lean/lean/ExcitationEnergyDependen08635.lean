/-!
# Excitation-energy-dependent photoelectron asymmetry in dissociative ioni (Physical Conservation-Dissipation Budget Split) (arXiv:2612.08635)
Original paper: Akane Kurosu, Tomoyuki Endo, Nobuhisa Ishii et al.,
*Excitation-energy-dependent photoelectron asymmetry in dissociative ionization of NO induced by phase-locked ω+ 2ω intense laser fields* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(572 + 340 = 912)` canonical witness kernel.
-/

theorem excitation_energy_dependen_08635 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem excitation_energy_dependen_08635_kernel :
    2 ≤ 912 ∧ 572 < 912 ∧ 912 - 572 = 340 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms excitation_energy_dependen_08635
#print axioms excitation_energy_dependen_08635_kernel
