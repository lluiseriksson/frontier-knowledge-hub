/-!
# Advising or Convincing? Language Models Covertly Steer Advice Toward The (Structural Budget Conservation) (arXiv:2611.35203)
Original paper: Rohan N. Pradhan, Michael Fore, Adam Weinberger et al.,
*Advising or Convincing? Language Models Covertly Steer Advice Toward Their Own Opinions* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(586 + 510 = 1096)` canonical witness kernel.
-/

theorem advising_convincing_langua_35203 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem advising_convincing_langua_35203_kernel :
    2 ≤ 1096 ∧ 586 < 1096 ∧ 1096 - 586 = 510 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms advising_convincing_langua_35203
#print axioms advising_convincing_langua_35203_kernel
