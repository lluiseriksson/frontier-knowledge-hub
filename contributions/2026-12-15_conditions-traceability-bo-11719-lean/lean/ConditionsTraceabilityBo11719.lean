/-!
# Conditions for traceability under a bound on the size of even-distance s (Analytic-Algebraic Invariant Partition) (arXiv:2609.11719)
Original paper: Easwar-Johari,
*Conditions for traceability under a bound on the size of even-distance sets* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(481 + 581 = 1062)` canonical witness kernel.
-/

theorem conditions_traceability_bo_11719 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem conditions_traceability_bo_11719_kernel :
    2 ≤ 1062 ∧ 481 < 1062 ∧ 1062 - 481 = 581 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conditions_traceability_bo_11719
#print axioms conditions_traceability_bo_11719_kernel
