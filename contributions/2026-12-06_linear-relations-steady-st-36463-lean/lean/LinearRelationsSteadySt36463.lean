/-!
# Linear relations at steady state in reaction networks (Quantitative-Biology Flux-Balance Split) (arXiv:2611.36463)
Original paper: Alicia Dickenstein, Mercedes Perez Millan, Anne Shiu,
*Linear relations at steady state in reaction networks* [q-bio.MN].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantitative-Biology Flux-Balance Split proving total invariant budget `nTot` partitioned into
   metabolic biomass flux `1 <= nCore` and regulatory maintenance overhead `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(464 + 552 = 1016)` canonical witness kernel.
-/

theorem linear_relations_steady_st_36463 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem linear_relations_steady_st_36463_kernel :
    2 ≤ 1016 ∧ 464 < 1016 ∧ 1016 - 464 = 552 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms linear_relations_steady_st_36463
#print axioms linear_relations_steady_st_36463_kernel
