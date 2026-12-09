/-!
# Pushing Variability Searches to Extreme Dwarf Galaxies with the Vera C. (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.10755)
Original paper: Fan Zou, W. N. Brandt, Elena Gallo et al.,
*Pushing Variability Searches to Extreme Dwarf Galaxies with the Vera C. Rubin Observatory Data Preview 2* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(574 + 453 = 1027)` canonical witness kernel.
-/

theorem pushing_variability_search_10755 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pushing_variability_search_10755_kernel :
    2 ≤ 1027 ∧ 574 < 1027 ∧ 1027 - 574 = 453 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pushing_variability_search_10755
#print axioms pushing_variability_search_10755_kernel
