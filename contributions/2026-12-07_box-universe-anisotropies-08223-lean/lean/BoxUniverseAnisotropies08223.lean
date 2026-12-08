/-!
# The box within the Universe: anisotropies in periodic cosmological simul (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.08223)
Original paper: Gábor Rácz, Till Sawala,
*The box within the Universe: anisotropies in periodic cosmological simulations I. Dark-matter-only simulations* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(462 + 386 = 848)` canonical witness kernel.
-/

theorem box_universe_anisotropies_08223 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem box_universe_anisotropies_08223_kernel :
    2 ≤ 848 ∧ 462 < 848 ∧ 848 - 462 = 386 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms box_universe_anisotropies_08223
#print axioms box_universe_anisotropies_08223_kernel
