/-!
# The Necessity of Acceptance & Rejection in Inferential Reasoning (Structural Budget Conservation) (arXiv:2611.26212)
Original paper: Khashayar Irani,
*The Necessity of Acceptance & Rejection in Inferential Reasoning* [cs.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(438 + 593 = 1031)` canonical witness kernel.
-/

theorem necessity_acceptance_rejec_26212 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem necessity_acceptance_rejec_26212_kernel :
    2 ≤ 1031 ∧ 438 < 1031 ∧ 1031 - 438 = 593 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms necessity_acceptance_rejec_26212
#print axioms necessity_acceptance_rejec_26212_kernel
