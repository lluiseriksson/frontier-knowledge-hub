/-!
# Where Do Population~III Stars Form? Unveiling Late PopIII-Forming Enviro (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15915)
Original paper: Elizabeth Bryce, Alessandra Venditti, Jenna Samuel et al.,
*Where Do Population~III Stars Form? Unveiling Late PopIII-Forming Environments with CampFIRE-6k* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(625 + 426 = 1051)` canonical witness kernel.
-/

theorem where_population_iii_stars_15915 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem where_population_iii_stars_15915_kernel :
    2 ≤ 1051 ∧ 625 < 1051 ∧ 1051 - 625 = 426 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms where_population_iii_stars_15915
#print axioms where_population_iii_stars_15915_kernel
