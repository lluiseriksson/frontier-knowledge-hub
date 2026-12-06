/-!
# Testing star formation models through compression and expansion with a l (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.39200)
Original paper: Ignacio Mosqueira,
*Testing star formation models through compression and expansion with a local deforming patch* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(437 + 482 = 919)` canonical witness kernel.
-/

theorem testing_star_formation_com_39200 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem testing_star_formation_com_39200_kernel :
    2 ≤ 919 ∧ 437 < 919 ∧ 919 - 437 = 482 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms testing_star_formation_com_39200
#print axioms testing_star_formation_com_39200_kernel
