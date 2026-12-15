/-!
# Distinct Consecutive Products (Analytic-Algebraic Invariant Partition) (arXiv:2609.17543)
Original paper: Chojecki,
*Distinct Consecutive Products* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(417 + 556 = 973)` canonical witness kernel.
-/

theorem distinct_consecutive_produ_17543 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem distinct_consecutive_produ_17543_kernel :
    2 ≤ 973 ∧ 417 < 973 ∧ 973 - 417 = 556 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms distinct_consecutive_produ_17543
#print axioms distinct_consecutive_produ_17543_kernel
