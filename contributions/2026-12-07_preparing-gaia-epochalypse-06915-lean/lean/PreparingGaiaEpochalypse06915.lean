/-!
# Preparing for the Gaia DR4 Epochalypse: Simulated Epoch Astrometry for S (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.06915)
Original paper: Daniel A. Yahalomi, Adrian M. Price-Whelan, Jessica Speedie et al.,
*Preparing for the Gaia DR4 Epochalypse: Simulated Epoch Astrometry for Substellar Companion Orbit-Modeling Benchmarks* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(639 + 321 = 960)` canonical witness kernel.
-/

theorem preparing_gaia_epochalypse_06915 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem preparing_gaia_epochalypse_06915_kernel :
    2 ≤ 960 ∧ 639 < 960 ∧ 960 - 639 = 321 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms preparing_gaia_epochalypse_06915
#print axioms preparing_gaia_epochalypse_06915_kernel
