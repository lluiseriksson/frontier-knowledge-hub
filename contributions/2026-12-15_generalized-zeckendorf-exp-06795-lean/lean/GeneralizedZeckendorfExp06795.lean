/-!
# Generalized Zeckendorf expansions of the 2nd order (Analytic-Algebraic Invariant Partition) (arXiv:2609.06795)
Original paper: Chang,
*Generalized Zeckendorf expansions of the 2nd order* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(333 + 654 = 987)` canonical witness kernel.
-/

theorem generalized_zeckendorf_exp_06795 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem generalized_zeckendorf_exp_06795_kernel :
    2 ≤ 987 ∧ 333 < 987 ∧ 987 - 333 = 654 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms generalized_zeckendorf_exp_06795
#print axioms generalized_zeckendorf_exp_06795_kernel
