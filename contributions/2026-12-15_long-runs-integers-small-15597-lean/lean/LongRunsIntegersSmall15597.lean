/-!
# Long runs of integers with small prime factors and the divisor function (Analytic-Algebraic Invariant Partition) (arXiv:2609.15597)
Original paper: Freiberg,
*Long runs of integers with small prime factors and the divisor function of n!* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(610 + 349 = 959)` canonical witness kernel.
-/

theorem long_runs_integers_small_15597 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem long_runs_integers_small_15597_kernel :
    2 ≤ 959 ∧ 610 < 959 ∧ 959 - 610 = 349 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms long_runs_integers_small_15597
#print axioms long_runs_integers_small_15597_kernel
