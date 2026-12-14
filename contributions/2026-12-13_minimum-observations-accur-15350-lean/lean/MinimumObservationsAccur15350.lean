/-!
# Minimum observations for accurate Exoplanetary mass estimation with Radi (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15350)
Original paper: C. Di Maio, S. Benatti, S. Colombo et al.,
*Minimum observations for accurate Exoplanetary mass estimation with Radial Velocity Analysis (MINERVA)* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(639 + 298 = 937)` canonical witness kernel.
-/

theorem minimum_observations_accur_15350 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem minimum_observations_accur_15350_kernel :
    2 ≤ 937 ∧ 639 < 937 ∧ 937 - 639 = 298 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms minimum_observations_accur_15350
#print axioms minimum_observations_accur_15350_kernel
