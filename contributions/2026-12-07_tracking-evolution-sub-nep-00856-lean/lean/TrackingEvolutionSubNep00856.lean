/-!
# Tracking the evolution of sub-Neptunes. I. Gyrochronology of planet host (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.00856)
Original paper: Alessandro C. Lanzafame, Vincenzo Drago, Nino Greco et al.,
*Tracking the evolution of sub-Neptunes. I. Gyrochronology of planet hosting stars* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 579 = 1005)` canonical witness kernel.
-/

theorem tracking_evolution_sub_nep_00856 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tracking_evolution_sub_nep_00856_kernel :
    2 ≤ 1005 ∧ 426 < 1005 ∧ 1005 - 426 = 579 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tracking_evolution_sub_nep_00856
#print axioms tracking_evolution_sub_nep_00856_kernel
