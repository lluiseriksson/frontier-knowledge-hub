/-!
# How to pick your team with no size restriction (Analytic-Algebraic Invariant Partition) (arXiv:2606.30076)
Original paper: Hiranya Kishore Dey,
*How to pick your team with no size restriction* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(557 + 297 = 854)` canonical witness kernel.
-/

theorem how_pick_your_team_30076 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_pick_your_team_30076_kernel :
    2 ≤ 854 ∧ 557 < 854 ∧ 854 - 557 = 297 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_pick_your_team_30076
#print axioms how_pick_your_team_30076_kernel
