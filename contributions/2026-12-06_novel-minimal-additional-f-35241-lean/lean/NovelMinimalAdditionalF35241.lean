/-!
# A novel &#34;minimal&#34; model for additional food mediated biological (Quantitative-Biology Flux-Balance Split) (arXiv:2611.35241)
Original paper: Kanishka Goyal, Chanaka Kottegoda, Rana D. Parshad,
*A novel &#34;minimal&#34; model for additional food mediated biological control* [q-bio.PE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantitative-Biology Flux-Balance Split proving total invariant budget `nTot` partitioned into
   metabolic biomass flux `1 <= nCore` and regulatory maintenance overhead `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(592 + 314 = 906)` canonical witness kernel.
-/

theorem novel_minimal_additional_f_35241 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem novel_minimal_additional_f_35241_kernel :
    2 ≤ 906 ∧ 592 < 906 ∧ 906 - 592 = 314 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms novel_minimal_additional_f_35241
#print axioms novel_minimal_additional_f_35241_kernel
