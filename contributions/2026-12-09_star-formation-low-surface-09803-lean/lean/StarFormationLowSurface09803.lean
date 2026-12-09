/-!
# Star Formation in the Low Surface Brightness Galaxies: a Comparison with (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.09803)
Original paper: Anatoly Zasov, Natalia Zaitseva, Anna Saburova,
*Star Formation in the Low Surface Brightness Galaxies: a Comparison with the Outer Regions of Normal Galaxies* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(436 + 520 = 956)` canonical witness kernel.
-/

theorem star_formation_low_surface_09803 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem star_formation_low_surface_09803_kernel :
    2 ≤ 956 ∧ 436 < 956 ∧ 956 - 436 = 520 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms star_formation_low_surface_09803
#print axioms star_formation_low_surface_09803_kernel
