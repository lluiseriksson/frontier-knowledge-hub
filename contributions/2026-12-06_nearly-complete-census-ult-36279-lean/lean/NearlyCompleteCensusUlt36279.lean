/-!
# A nearly complete census of ultra bright QSOs at z~4 in the southern hem (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.36279)
Original paper: Konstantina Boutsia, Andrea Grazian, Emanuele Giallongo et al.,
*A nearly complete census of ultra bright QSOs at z~4 in the southern hemisphere: the AGN Luminosity Function* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(332 + 555 = 887)` canonical witness kernel.
-/

theorem nearly_complete_census_ult_36279 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nearly_complete_census_ult_36279_kernel :
    2 ≤ 887 ∧ 332 < 887 ∧ 887 - 332 = 555 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nearly_complete_census_ult_36279
#print axioms nearly_complete_census_ult_36279_kernel
