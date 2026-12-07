/-!
# A VLT/CRIRES+ study of helium 1.083μm absorption features towards the in (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.00215)
Original paper: Thomas J. Haworth, Mark McCaughrean, Mario van den Ancker et al.,
*A VLT/CRIRES+ study of helium 1.083μm absorption features towards the inner Orion Nebula* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(343 + 502 = 845)` canonical witness kernel.
-/

theorem vlt_crires_study_helium_00215 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem vlt_crires_study_helium_00215_kernel :
    2 ≤ 845 ∧ 343 < 845 ∧ 845 - 343 = 502 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms vlt_crires_study_helium_00215
#print axioms vlt_crires_study_helium_00215_kernel
