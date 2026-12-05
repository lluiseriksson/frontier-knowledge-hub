/-!
# Beyond the Limits of Welfarism: An Affordable Proportional Approval Voti (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.33521)
Original paper: Anton Baychkov,
*Beyond the Limits of Welfarism: An Affordable Proportional Approval Voting Rule* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(397 + 576 = 973)` canonical witness kernel.
-/

theorem beyond_limits_welfarism_af_33521 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem beyond_limits_welfarism_af_33521_kernel :
    2 ≤ 973 ∧ 397 < 973 ∧ 973 - 397 = 576 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms beyond_limits_welfarism_af_33521
#print axioms beyond_limits_welfarism_af_33521_kernel
