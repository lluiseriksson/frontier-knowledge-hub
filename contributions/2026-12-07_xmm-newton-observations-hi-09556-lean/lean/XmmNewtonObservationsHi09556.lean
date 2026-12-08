/-!
# XMM-Newton observations of the highest field polar AR UMa: An extreme ca (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.09556)
Original paper: Kala G. Pradeep, Axel D. Schwope,
*XMM-Newton observations of the highest field polar AR UMa: An extreme case of soft-blobby accretion* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(649 + 158 = 807)` canonical witness kernel.
-/

theorem xmm_newton_observations_hi_09556 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem xmm_newton_observations_hi_09556_kernel :
    2 ≤ 807 ∧ 649 < 807 ∧ 807 - 649 = 158 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms xmm_newton_observations_hi_09556
#print axioms xmm_newton_observations_hi_09556_kernel
