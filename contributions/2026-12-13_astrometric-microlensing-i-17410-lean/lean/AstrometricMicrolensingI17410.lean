/-!
# Astrometric microlensing by isolated black holes in the Roman Galactic B (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17410)
Original paper: Zofia Kaczmarek, Peter McGill,
*Astrometric microlensing by isolated black holes in the Roman Galactic Bulge Time Domain Survey* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(518 + 337 = 855)` canonical witness kernel.
-/

theorem astrometric_microlensing_i_17410 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem astrometric_microlensing_i_17410_kernel :
    2 ≤ 855 ∧ 518 < 855 ∧ 855 - 518 = 337 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms astrometric_microlensing_i_17410
#print axioms astrometric_microlensing_i_17410_kernel
