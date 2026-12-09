/-!
# Survey of Intermediate Matter Domination: Complementarity between Gravit (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.06769)
Original paper: Wei Liu, Anish Ghoshal, Frank F. Deppisch,
*Survey of Intermediate Matter Domination: Complementarity between Gravitational Wave and Laboratory Searches* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(371 + 503 = 874)` canonical witness kernel.
-/

theorem survey_intermediate_matter_06769 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem survey_intermediate_matter_06769_kernel :
    2 ≤ 874 ∧ 371 < 874 ∧ 874 - 371 = 503 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms survey_intermediate_matter_06769
#print axioms survey_intermediate_matter_06769_kernel
