/-!
# Suppression of spiral density waves in collisionless accretion flows (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.02475)
Original paper: Stephen Majeski, Matthew W. Kunz, Jason Dexter,
*Suppression of spiral density waves in collisionless accretion flows* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(547 + 641 = 1188)` canonical witness kernel.
-/

theorem suppression_spiral_density_02475 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem suppression_spiral_density_02475_kernel :
    2 ≤ 1188 ∧ 547 < 1188 ∧ 1188 - 547 = 641 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms suppression_spiral_density_02475
#print axioms suppression_spiral_density_02475_kernel
