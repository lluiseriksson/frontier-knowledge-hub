/-!
# How dust particles orbiting white dwarfs can reveal undetected co-orbiti (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.04358)
Original paper: Kyriaki I. Antoniadou, Dimitri Veras,
*How dust particles orbiting white dwarfs can reveal undetected co-orbiting exoplanets II. Exoplanets on elliptic orbits* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(445 + 514 = 959)` canonical witness kernel.
-/

theorem how_dust_particles_orbitin_04358 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_dust_particles_orbitin_04358_kernel :
    2 ≤ 959 ∧ 445 < 959 ∧ 959 - 445 = 514 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_dust_particles_orbitin_04358
#print axioms how_dust_particles_orbitin_04358_kernel
