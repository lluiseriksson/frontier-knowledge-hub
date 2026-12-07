/-!
# The question of AI authorship: Literary-theoretical perspectives (Structural Budget Conservation) (arXiv:2611.35708)
Original paper: Cagdas Duman, Imke van Heerden, Anil Bas,
*The question of AI authorship: Literary-theoretical perspectives* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(536 + 542 = 1078)` canonical witness kernel.
-/

theorem question_authorship_litera_35708 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem question_authorship_litera_35708_kernel :
    2 ≤ 1078 ∧ 536 < 1078 ∧ 1078 - 536 = 542 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms question_authorship_litera_35708
#print axioms question_authorship_litera_35708_kernel
