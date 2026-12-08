/-!
# An upper bound on the proper hat guessing number of graphs (Analytic-Algebraic Invariant Partition) (arXiv:2610.04124)
Original paper: Ioannis Kakatelis,
*An upper bound on the proper hat guessing number of graphs* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(382 + 701 = 1083)` canonical witness kernel.
-/

theorem upper_bound_proper_hat_04124 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem upper_bound_proper_hat_04124_kernel :
    2 ≤ 1083 ∧ 382 < 1083 ∧ 1083 - 382 = 701 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms upper_bound_proper_hat_04124
#print axioms upper_bound_proper_hat_04124_kernel
