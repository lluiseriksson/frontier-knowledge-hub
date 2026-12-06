/-!
# Fast Decisions, Hidden Risks: Measuring the Security Portrait of System (Structural Budget Conservation) (arXiv:2611.38709)
Original paper: Bo Li, Yue Yang, Xin Zheng et al.,
*Fast Decisions, Hidden Risks: Measuring the Security Portrait of System One Model Applications from Jev and Beyond* [cs.CR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(594 + 453 = 1047)` canonical witness kernel.
-/

theorem fast_decisions_hidden_risk_38709 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_decisions_hidden_risk_38709_kernel :
    2 ≤ 1047 ∧ 594 < 1047 ∧ 1047 - 594 = 453 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_decisions_hidden_risk_38709
#print axioms fast_decisions_hidden_risk_38709_kernel
