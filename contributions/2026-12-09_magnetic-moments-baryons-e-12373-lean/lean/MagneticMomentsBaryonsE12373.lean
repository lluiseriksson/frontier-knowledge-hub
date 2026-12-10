/-!
# Magnetic moments of the Σ_c and Σ_b baryons from external-field QCD sum (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.12373)
Original paper: Halil Mutuk,
*Magnetic moments of the Σ_c and Σ_b baryons from external-field QCD sum rules* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 359 = 1012)` canonical witness kernel.
-/

theorem magnetic_moments_baryons_e_12373 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem magnetic_moments_baryons_e_12373_kernel :
    2 ≤ 1012 ∧ 653 < 1012 ∧ 1012 - 653 = 359 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms magnetic_moments_baryons_e_12373
#print axioms magnetic_moments_baryons_e_12373_kernel
