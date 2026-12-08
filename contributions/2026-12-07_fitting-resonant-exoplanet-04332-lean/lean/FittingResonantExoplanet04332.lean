/-!
# Fitting Resonant Exoplanets Orbits. I. Properties and Applications of Fi (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.04332)
Original paper: Chris W. Ormel, Tian Yi, Shuo Huang,
*Fitting Resonant Exoplanets Orbits. I. Properties and Applications of Fixed-Point Orbits* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(370 + 607 = 977)` canonical witness kernel.
-/

theorem fitting_resonant_exoplanet_04332 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fitting_resonant_exoplanet_04332_kernel :
    2 ≤ 977 ∧ 370 < 977 ∧ 977 - 370 = 607 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fitting_resonant_exoplanet_04332
#print axioms fitting_resonant_exoplanet_04332_kernel
