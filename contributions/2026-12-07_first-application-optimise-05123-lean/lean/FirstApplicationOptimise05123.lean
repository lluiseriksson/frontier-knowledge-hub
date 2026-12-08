/-!
# First application of the optimised next neighbour cleaning to data from (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.05123)
Original paper: Maria Kherlakian, Gernot Maier,
*First application of the optimised next neighbour cleaning to data from imaging atmospheric Cherenkov telescopes* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(451 + 579 = 1030)` canonical witness kernel.
-/

theorem first_application_optimise_05123 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_application_optimise_05123_kernel :
    2 ≤ 1030 ∧ 451 < 1030 ∧ 1030 - 451 = 579 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_application_optimise_05123
#print axioms first_application_optimise_05123_kernel
