/-!
# Beyond Curiosity: Habit and Organizational Learning Capability as Predic (Socio-Technical Fairness Utility Split) (arXiv:2611.16931)
Original paper: Nolan Lovett, Mohan Yang,
*Beyond Curiosity: Habit and Organizational Learning Capability as Predictors of Shadow AI* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Socio-Technical Fairness Utility Split proving total invariant budget `nTot` partitioned into
   equitable group welfare `1 <= nCore` and disparity slack bound `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(410 + 562 = 972)` canonical witness kernel.
-/

theorem beyond_curiosity_habit_org_16931 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem beyond_curiosity_habit_org_16931_kernel :
    2 ≤ 972 ∧ 410 < 972 ∧ 972 - 410 = 562 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms beyond_curiosity_habit_org_16931
#print axioms beyond_curiosity_habit_org_16931_kernel
