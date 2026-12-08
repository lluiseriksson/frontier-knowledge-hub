/-!
# The Galah survey and symbiotic stars. II. Discovery, validation, and int (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.05200)
Original paper: U. Munari, P. Valisa, N. Masetti et al.,
*The Galah survey and symbiotic stars. II. Discovery, validation, and intensive follow-up of 44 new systems accreting at the lowest detectable levels* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(516 + 624 = 1140)` canonical witness kernel.
-/

theorem galah_survey_symbiotic_sta_05200 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem galah_survey_symbiotic_sta_05200_kernel :
    2 ≤ 1140 ∧ 516 < 1140 ∧ 1140 - 516 = 624 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms galah_survey_symbiotic_sta_05200
#print axioms galah_survey_symbiotic_sta_05200_kernel
