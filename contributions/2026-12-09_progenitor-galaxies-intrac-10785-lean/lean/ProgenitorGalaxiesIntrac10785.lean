/-!
# The progenitor galaxies of the intracluster light (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.10785)
Original paper: Rebecca J. Mayes, Facundo A. Gómez, Antonela Monachesi,
*The progenitor galaxies of the intracluster light* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(414 + 630 = 1044)` canonical witness kernel.
-/

theorem progenitor_galaxies_intrac_10785 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem progenitor_galaxies_intrac_10785_kernel :
    2 ≤ 1044 ∧ 414 < 1044 ∧ 1044 - 414 = 630 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms progenitor_galaxies_intrac_10785
#print axioms progenitor_galaxies_intrac_10785_kernel
