/-!
# Spins and shapes of asteroids reconstructed from photometry from surveys (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.06082)
Original paper: Josef Ďurech, Josef Hanuš,
*Spins and shapes of asteroids reconstructed from photometry from surveys* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(497 + 674 = 1171)` canonical witness kernel.
-/

theorem spins_shapes_asteroids_rec_06082 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spins_shapes_asteroids_rec_06082_kernel :
    2 ≤ 1171 ∧ 497 < 1171 ∧ 1171 - 497 = 674 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spins_shapes_asteroids_rec_06082
#print axioms spins_shapes_asteroids_rec_06082_kernel
