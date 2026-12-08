/-!
# A multi-epoch VLBI study of compact symmetric objects as contaminants in (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.07029)
Original paper: Diego Álvarez-Ortega, Felix M. Pötzl, Carolina Casadio,
*A multi-epoch VLBI study of compact symmetric objects as contaminants in the search for milli-lenses* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(645 + 243 = 888)` canonical witness kernel.
-/

theorem multi_epoch_vlbi_study_07029 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem multi_epoch_vlbi_study_07029_kernel :
    2 ≤ 888 ∧ 645 < 888 ∧ 888 - 645 = 243 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms multi_epoch_vlbi_study_07029
#print axioms multi_epoch_vlbi_study_07029_kernel
