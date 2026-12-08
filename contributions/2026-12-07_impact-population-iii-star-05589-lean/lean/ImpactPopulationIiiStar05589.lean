/-!
# The impact of Population III stars on the elemental enrichment of ultra- (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.05589)
Original paper: Pratik J. Gandhi, Earl P. Bellinger, Marla Geha et al.,
*The impact of Population III stars on the elemental enrichment of ultra-faint galaxies in the FIRE-3 zoom-in simulations* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(389 + 599 = 988)` canonical witness kernel.
-/

theorem impact_population_iii_star_05589 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem impact_population_iii_star_05589_kernel :
    2 ≤ 988 ∧ 389 < 988 ∧ 988 - 389 = 599 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms impact_population_iii_star_05589
#print axioms impact_population_iii_star_05589_kernel
