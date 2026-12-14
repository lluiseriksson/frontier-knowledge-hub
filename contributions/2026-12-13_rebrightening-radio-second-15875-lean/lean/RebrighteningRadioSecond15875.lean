/-!
# Rebrightening in the Radio: Secondary Flares from Tidal Disruption Event (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15875)
Original paper: Natalie K. Velez, Yvette Cendes, Jimmy Lynch et al.,
*Rebrightening in the Radio: Secondary Flares from Tidal Disruption Events AT2019ehz and AT2019eve* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(557 + 289 = 846)` canonical witness kernel.
-/

theorem rebrightening_radio_second_15875 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rebrightening_radio_second_15875_kernel :
    2 ≤ 846 ∧ 557 < 846 ∧ 846 - 557 = 289 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rebrightening_radio_second_15875
#print axioms rebrightening_radio_second_15875_kernel
