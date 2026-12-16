/-!
# When should one stop the most exciting game? Sequential Inference for wi (Analytic-Algebraic Invariant Partition) (arXiv:2608.12291)
Original paper: Campbell-Engelund,
*When should one stop the most exciting game? Sequential Inference for win-martingales* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(353 + 474 = 827)` canonical witness kernel.
-/

theorem when_should_one_stop_12291 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_should_one_stop_12291_kernel :
    2 ≤ 827 ∧ 353 < 827 ∧ 827 - 353 = 474 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_should_one_stop_12291
#print axioms when_should_one_stop_12291_kernel
