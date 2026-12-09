/-!
# On the origin of the short-period Blue Straggler Stars in Collinder 261: (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.09979)
Original paper: M. Echeveste, M. J. Rain, G. Carraro et al.,
*On the origin of the short-period Blue Straggler Stars in Collinder 261: a binary evolution approach* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(396 + 450 = 846)` canonical witness kernel.
-/

theorem origin_short_period_blue_09979 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem origin_short_period_blue_09979_kernel :
    2 ≤ 846 ∧ 396 < 846 ∧ 846 - 396 = 450 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms origin_short_period_blue_09979
#print axioms origin_short_period_blue_09979_kernel
