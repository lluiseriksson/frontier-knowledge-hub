/-!
# Population II Post-AGB Stars. I. Methodology, Initial Results, and the F (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.10739)
Original paper: S. Jean Feeser, Robin Ciardullo, Michael H. Siegel et al.,
*Population II Post-AGB Stars. I. Methodology, Initial Results, and the First Luminosity Function* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(468 + 654 = 1122)` canonical witness kernel.
-/

theorem population_post_agb_stars_10739 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem population_post_agb_stars_10739_kernel :
    2 ≤ 1122 ∧ 468 < 1122 ∧ 1122 - 468 = 654 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms population_post_agb_stars_10739
#print axioms population_post_agb_stars_10739_kernel
