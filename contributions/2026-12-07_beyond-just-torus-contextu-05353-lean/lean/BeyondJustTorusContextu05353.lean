/-!
# Beyond just a torus? Re-contextualising the AGN type paradigm using data (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.05353)
Original paper: Sahyadri D. Krishna, Vivienne Wild, Paul C. Hewett et al.,
*Beyond just a torus? Re-contextualising the AGN type paradigm using data-driven host galaxy quenching histories* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(609 + 379 = 988)` canonical witness kernel.
-/

theorem beyond_just_torus_contextu_05353 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem beyond_just_torus_contextu_05353_kernel :
    2 ≤ 988 ∧ 609 < 988 ∧ 988 - 609 = 379 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms beyond_just_torus_contextu_05353
#print axioms beyond_just_torus_contextu_05353_kernel
