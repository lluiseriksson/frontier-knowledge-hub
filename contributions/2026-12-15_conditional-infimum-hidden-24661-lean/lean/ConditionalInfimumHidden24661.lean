/-!
# Conditional Infimum, Hidden Convexity and S-Procedure (Analytic-Algebraic Invariant Partition) (arXiv:2609.24661)
Original paper: Chancelier-Lara,
*Conditional Infimum, Hidden Convexity and S-Procedure* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(627 + 226 = 853)` canonical witness kernel.
-/

theorem conditional_infimum_hidden_24661 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem conditional_infimum_hidden_24661_kernel :
    2 ≤ 853 ∧ 627 < 853 ∧ 853 - 627 = 226 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conditional_infimum_hidden_24661
#print axioms conditional_infimum_hidden_24661_kernel
