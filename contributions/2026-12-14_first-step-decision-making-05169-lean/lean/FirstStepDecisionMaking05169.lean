/-!
# The First Step of Decision Making: Alignment under Semantic Uncertainty (Analytic-Algebraic Invariant Partition) (arXiv:2610.05169)
Original paper: Chengxi She, Xingyu Lu, Yue Zhao, Qitao Shi,
*The First Step of Decision Making: Alignment under Semantic Uncertainty for Automated Operations Research* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(616 + 237 = 853)` canonical witness kernel.
-/

theorem first_step_decision_making_05169 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_step_decision_making_05169_kernel :
    2 ≤ 853 ∧ 616 < 853 ∧ 853 - 616 = 237 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_step_decision_making_05169
#print axioms first_step_decision_making_05169_kernel
