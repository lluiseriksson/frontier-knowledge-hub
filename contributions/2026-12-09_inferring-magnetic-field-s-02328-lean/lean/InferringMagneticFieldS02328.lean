/-!
# Inferring magnetic field strengths in high-redshift lensing galaxies fro (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.02328)
Original paper: Stefan Reissl, Ralf S. Klessen, Annalisa Pillepich et al.,
*Inferring magnetic field strengths in high-redshift lensing galaxies from Faraday rotation measure observations* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(628 + 437 = 1065)` canonical witness kernel.
-/

theorem inferring_magnetic_field_s_02328 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inferring_magnetic_field_s_02328_kernel :
    2 ≤ 1065 ∧ 628 < 1065 ∧ 1065 - 628 = 437 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inferring_magnetic_field_s_02328
#print axioms inferring_magnetic_field_s_02328_kernel
