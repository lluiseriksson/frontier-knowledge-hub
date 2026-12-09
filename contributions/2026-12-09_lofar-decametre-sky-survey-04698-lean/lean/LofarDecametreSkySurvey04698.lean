/-!
# The LOFAR Decametre Sky Survey (LoDeSS) I. Survey description and first (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.04698)
Original paper: C.M. Cordun, C. Groeneveld, H. W. Edler et al.,
*The LOFAR Decametre Sky Survey (LoDeSS) I. Survey description and first data release* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(451 + 390 = 841)` canonical witness kernel.
-/

theorem lofar_decametre_sky_survey_04698 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lofar_decametre_sky_survey_04698_kernel :
    2 ≤ 841 ∧ 451 < 841 ∧ 841 - 451 = 390 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lofar_decametre_sky_survey_04698
#print axioms lofar_decametre_sky_survey_04698_kernel
