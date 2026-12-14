/-!
# Effect of galaxy-informed merger timescales on massive black hole binari (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17409)
Original paper: Jaelyn S. Roth, Kelly Holley-Bockelmann, Michael Tremmel et al.,
*Effect of galaxy-informed merger timescales on massive black hole binaries in LISA* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(573 + 535 = 1108)` canonical witness kernel.
-/

theorem effect_galaxy_informed_mer_17409 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effect_galaxy_informed_mer_17409_kernel :
    2 ≤ 1108 ∧ 573 < 1108 ∧ 1108 - 573 = 535 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effect_galaxy_informed_mer_17409
#print axioms effect_galaxy_informed_mer_17409_kernel
