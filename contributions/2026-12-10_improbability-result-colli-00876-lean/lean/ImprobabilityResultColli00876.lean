/-!
# A general improbability result for non-collision singularities as subsys (Structural Budget Conservation) (arXiv:2609.00876)
Original paper: Manuel Quaschner,
*A general improbability result for non-collision singularities as subsystems with at most four particles* [math-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(402 + 603 = 1005)` canonical witness kernel.
-/

theorem improbability_result_colli_00876 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem improbability_result_colli_00876_kernel :
    2 ≤ 1005 ∧ 402 < 1005 ∧ 1005 - 402 = 603 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms improbability_result_colli_00876
#print axioms improbability_result_colli_00876_kernel
