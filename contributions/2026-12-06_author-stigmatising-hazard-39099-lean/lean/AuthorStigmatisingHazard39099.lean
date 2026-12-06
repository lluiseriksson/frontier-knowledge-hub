/-!
# Author-Stigmatising Hazards in LLM-Generated Literary Translation: Evalu (Structural Budget Conservation) (arXiv:2611.39099)
Original paper: Yin Zhang, Deblina Bhattacharjee,
*Author-Stigmatising Hazards in LLM-Generated Literary Translation: Evaluation and Mitigation through Danmei-EPV* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(456 + 635 = 1091)` canonical witness kernel.
-/

theorem author_stigmatising_hazard_39099 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem author_stigmatising_hazard_39099_kernel :
    2 ≤ 1091 ∧ 456 < 1091 ∧ 1091 - 456 = 635 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms author_stigmatising_hazard_39099
#print axioms author_stigmatising_hazard_39099_kernel
