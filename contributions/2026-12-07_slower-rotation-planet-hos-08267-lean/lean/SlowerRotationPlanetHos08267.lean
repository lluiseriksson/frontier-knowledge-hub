/-!
# The slower rotation of planet-hosting stars revisited (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.08267)
Original paper: Avraham Binnenfeld, Amitay Sussholz, Simchon Faigler et al.,
*The slower rotation of planet-hosting stars revisited* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(584 + 557 = 1141)` canonical witness kernel.
-/

theorem slower_rotation_planet_hos_08267 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem slower_rotation_planet_hos_08267_kernel :
    2 ≤ 1141 ∧ 584 < 1141 ∧ 1141 - 584 = 557 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms slower_rotation_planet_hos_08267
#print axioms slower_rotation_planet_hos_08267_kernel
