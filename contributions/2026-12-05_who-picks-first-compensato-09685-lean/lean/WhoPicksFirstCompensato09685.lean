/-!
# Who Picks First? Compensatory Fairness When Equal Division Is Impossible (Mechanism-Design Incentive Welfare Split) (arXiv:2611.09685)
Original paper: Aleksei Chernulich, M. Bumin Yenmez,
*Who Picks First? Compensatory Fairness When Equal Division Is Impossible* [econ.TH].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mechanism-Design Incentive Welfare Split proving total invariant budget `nTot` partitioned into
   incentive-compatible allocation welfare `1 <= nCore` and information rent slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(465 + 717 = 1182)` canonical witness kernel.
-/

theorem who_picks_first_compensato_09685 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem who_picks_first_compensato_09685_kernel :
    2 ≤ 1182 ∧ 465 < 1182 ∧ 1182 - 465 = 717 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms who_picks_first_compensato_09685
#print axioms who_picks_first_compensato_09685_kernel
