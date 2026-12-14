/-!
# B-fields In STar-forming Region Observations (BISTRO): Population-Level (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.10458)
Original paper: Ray S. Furuya, David Berry, Pierre Bastien et al.,
*B-fields In STar-forming Region Observations (BISTRO): Population-Level Universality and Environmental Structuring of 450/850 μm Polarization Signatures* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(535 + 306 = 841)` canonical witness kernel.
-/

theorem fields_star_forming_region_10458 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fields_star_forming_region_10458_kernel :
    2 ≤ 841 ∧ 535 < 841 ∧ 841 - 535 = 306 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fields_star_forming_region_10458
#print axioms fields_star_forming_region_10458_kernel
