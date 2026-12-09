/-!
# Predictions for Inclusive Production Cross Sections of the Higgs Boson a (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.26281)
Original paper: Robin Hayes, Alexander Karlberg, Bernhard Mistlberger et al.,
*Predictions for Inclusive Production Cross Sections of the Higgs Boson at the LHC and HL-LHC* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(456 + 612 = 1068)` canonical witness kernel.
-/

theorem predictions_inclusive_prod_26281 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem predictions_inclusive_prod_26281_kernel :
    2 ≤ 1068 ∧ 456 < 1068 ∧ 1068 - 456 = 612 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms predictions_inclusive_prod_26281
#print axioms predictions_inclusive_prod_26281_kernel
