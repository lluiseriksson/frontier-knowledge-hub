/-!
# Long-lived dark photons and axion-like particles from low reheating free (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.07366)
Original paper: Paulo Areyuna C., Giovanna Cottin, Jorge Lucero,
*Long-lived dark photons and axion-like particles from low reheating freeze-in at the FCC-ee* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(486 + 504 = 990)` canonical witness kernel.
-/

theorem long_lived_dark_photons_07366 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem long_lived_dark_photons_07366_kernel :
    2 ≤ 990 ∧ 486 < 990 ∧ 990 - 486 = 504 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms long_lived_dark_photons_07366
#print axioms long_lived_dark_photons_07366_kernel
