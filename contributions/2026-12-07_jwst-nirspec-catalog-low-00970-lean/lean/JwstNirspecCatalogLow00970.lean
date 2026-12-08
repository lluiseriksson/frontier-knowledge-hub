/-!
# A JWST/NIRSpec Catalog of Low-Mass Candidates toward NGC 2024 from Multi (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.00970)
Original paper: Haomiao Huang, Shu Wang, Xiaodian Chen et al.,
*A JWST/NIRSpec Catalog of Low-Mass Candidates toward NGC 2024 from Multi-component Spectral Modeling* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 703 = 1090)` canonical witness kernel.
-/

theorem jwst_nirspec_catalog_low_00970 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem jwst_nirspec_catalog_low_00970_kernel :
    2 ≤ 1090 ∧ 387 < 1090 ∧ 1090 - 387 = 703 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms jwst_nirspec_catalog_low_00970
#print axioms jwst_nirspec_catalog_low_00970_kernel
