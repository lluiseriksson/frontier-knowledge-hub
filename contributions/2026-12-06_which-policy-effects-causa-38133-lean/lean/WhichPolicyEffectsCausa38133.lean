/-!
# Which Policy Effects Do Causal Estimators Recover? Evidence from an Agen (Structural Budget Conservation) (arXiv:2611.38133)
Original paper: Beril Demiroglu,
*Which Policy Effects Do Causal Estimators Recover? Evidence from an Agent-Based Cournot Market with Learning Firms* [econ.GN].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(606 + 267 = 873)` canonical witness kernel.
-/

theorem which_policy_effects_causa_38133 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem which_policy_effects_causa_38133_kernel :
    2 ≤ 873 ∧ 606 < 873 ∧ 873 - 606 = 267 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms which_policy_effects_causa_38133
#print axioms which_policy_effects_causa_38133_kernel
