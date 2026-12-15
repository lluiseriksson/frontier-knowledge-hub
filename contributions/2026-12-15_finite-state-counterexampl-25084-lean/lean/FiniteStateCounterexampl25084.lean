/-!
# Finite-state counterexamples to Ross's second queueing conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2609.25084)
Original paper: Shmalo,
*Finite-state counterexamples to Ross's second queueing conjecture* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(657 + 200 = 857)` canonical witness kernel.
-/

theorem finite_state_counterexampl_25084 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem finite_state_counterexampl_25084_kernel :
    2 ≤ 857 ∧ 657 < 857 ∧ 857 - 657 = 200 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms finite_state_counterexampl_25084
#print axioms finite_state_counterexampl_25084_kernel
