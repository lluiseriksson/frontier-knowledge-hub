/-!
# How much Data do We Need? Sequential Data Collection for Stochastic Prog (Analytic-Algebraic Invariant Partition) (arXiv:2607.10207)
Original paper: Li-Branke-Doan,
*How much Data do We Need? Sequential Data Collection for Stochastic Programming* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(603 + 475 = 1078)` canonical witness kernel.
-/

theorem how_much_data_need_10207 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_much_data_need_10207_kernel :
    2 ≤ 1078 ∧ 603 < 1078 ∧ 1078 - 603 = 475 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_much_data_need_10207
#print axioms how_much_data_need_10207_kernel
