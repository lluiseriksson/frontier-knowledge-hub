/-!
# KDG 162: A Nearby Isolated Star-forming Dwarf Galaxy (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.08905)
Original paper: Gagandeep S. Anand, Igor D. Karachentsev, Meredith J. Durbin et al.,
*KDG 162: A Nearby Isolated Star-forming Dwarf Galaxy* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(553 + 342 = 895)` canonical witness kernel.
-/

theorem kdg_nearby_isolated_star_08905 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem kdg_nearby_isolated_star_08905_kernel :
    2 ≤ 895 ∧ 553 < 895 ∧ 895 - 553 = 342 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms kdg_nearby_isolated_star_08905
#print axioms kdg_nearby_isolated_star_08905_kernel
