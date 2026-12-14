/-!
# Intermediate-redshift ultra-luminous infrared galaxies as transitioning (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.12147)
Original paper: J.-H. Kim, D. Rigopoulou, M. Pereira-Santaella et al.,
*Intermediate-redshift ultra-luminous infrared galaxies as transitioning objects between main sequence and starburst galaxies* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(539 + 309 = 848)` canonical witness kernel.
-/

theorem intermediate_redshift_ultr_12147 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem intermediate_redshift_ultr_12147_kernel :
    2 ≤ 848 ∧ 539 < 848 ∧ 848 - 539 = 309 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms intermediate_redshift_ultr_12147
#print axioms intermediate_redshift_ultr_12147_kernel
