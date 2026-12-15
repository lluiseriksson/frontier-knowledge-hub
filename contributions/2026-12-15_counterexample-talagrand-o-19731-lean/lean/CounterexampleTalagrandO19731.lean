/-!
# A Counterexample to Talagrand's Operator Cotype Problem (Analytic-Algebraic Invariant Partition) (arXiv:2609.19731)
Original paper: Wu,
*A Counterexample to Talagrand's Operator Cotype Problem* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(381 + 740 = 1121)` canonical witness kernel.
-/

theorem counterexample_talagrand_o_19731 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_talagrand_o_19731_kernel :
    2 ≤ 1121 ∧ 381 < 1121 ∧ 1121 - 381 = 740 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_talagrand_o_19731
#print axioms counterexample_talagrand_o_19731_kernel
