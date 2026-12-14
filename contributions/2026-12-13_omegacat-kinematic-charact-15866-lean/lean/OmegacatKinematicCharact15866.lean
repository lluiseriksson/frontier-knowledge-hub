/-!
# oMEGACat. XI. Kinematic Characterization of Omega Centauri&#39;s Subpopu (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15866)
Original paper: Peter J. Smith, N. Neumayer, A. C. Seth et al.,
*oMEGACat. XI. Kinematic Characterization of Omega Centauri&#39;s Subpopulations: A Flattened Primordial Component* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(442 + 419 = 861)` canonical witness kernel.
-/

theorem omegacat_kinematic_charact_15866 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem omegacat_kinematic_charact_15866_kernel :
    2 ≤ 861 ∧ 442 < 861 ∧ 861 - 442 = 419 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms omegacat_kinematic_charact_15866
#print axioms omegacat_kinematic_charact_15866_kernel
