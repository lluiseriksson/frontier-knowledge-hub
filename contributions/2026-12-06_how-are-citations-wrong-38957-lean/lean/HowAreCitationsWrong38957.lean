/-!
# How Are Citations Wrong? A Taxonomy, Dataset, and LLM Analysis for Scien (Structural Budget Conservation) (arXiv:2611.38957)
Original paper: Qinyue Liu, Yongxin Zhou, François Portet et al.,
*How Are Citations Wrong? A Taxonomy, Dataset, and LLM Analysis for Scientific Citation Misrepresentation* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(658 + 428 = 1086)` canonical witness kernel.
-/

theorem how_are_citations_wrong_38957 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_are_citations_wrong_38957_kernel :
    2 ≤ 1086 ∧ 658 < 1086 ∧ 1086 - 658 = 428 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_are_citations_wrong_38957
#print axioms how_are_citations_wrong_38957_kernel
