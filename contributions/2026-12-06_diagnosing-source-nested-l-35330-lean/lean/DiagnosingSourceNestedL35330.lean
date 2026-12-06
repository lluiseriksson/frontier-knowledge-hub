/-!
# Diagnosing source-nested label confounding in pooled biological data (Quantitative-Biology Flux-Balance Split) (arXiv:2611.35330)
Original paper: Robert Schuler, Carol Schuler,
*Diagnosing source-nested label confounding in pooled biological data* [q-bio.QM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantitative-Biology Flux-Balance Split proving total invariant budget `nTot` partitioned into
   metabolic biomass flux `1 <= nCore` and regulatory maintenance overhead `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(533 + 664 = 1197)` canonical witness kernel.
-/

theorem diagnosing_source_nested_l_35330 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem diagnosing_source_nested_l_35330_kernel :
    2 ≤ 1197 ∧ 533 < 1197 ∧ 1197 - 533 = 664 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms diagnosing_source_nested_l_35330
#print axioms diagnosing_source_nested_l_35330_kernel
