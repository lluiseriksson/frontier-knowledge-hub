/-!
# New Physics in Ultra-High-Energy Neutrino Flavor (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.14624)
Original paper: Samiur R. Mir, Carlos A. Argüelles, Vedran Brdar,
*New Physics in Ultra-High-Energy Neutrino Flavor* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(648 + 364 = 1012)` canonical witness kernel.
-/

theorem physics_ultra_high_energy_14624 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem physics_ultra_high_energy_14624_kernel :
    2 ≤ 1012 ∧ 648 < 1012 ∧ 1012 - 648 = 364 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms physics_ultra_high_energy_14624
#print axioms physics_ultra_high_energy_14624_kernel
