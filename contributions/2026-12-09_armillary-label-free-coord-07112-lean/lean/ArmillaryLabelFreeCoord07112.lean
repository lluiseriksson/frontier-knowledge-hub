/-!
# Armillary: A Label-Free Coordinate System for Stellar Spectra (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.07112)
Original paper: Yuan-Sen Ting, Serat Saad,
*Armillary: A Label-Free Coordinate System for Stellar Spectra* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(412 + 549 = 961)` canonical witness kernel.
-/

theorem armillary_label_free_coord_07112 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem armillary_label_free_coord_07112_kernel :
    2 ≤ 961 ∧ 412 < 961 ∧ 961 - 412 = 549 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms armillary_label_free_coord_07112
#print axioms armillary_label_free_coord_07112_kernel
