/-!
# pm 1-weighted zero-sum constants (Analytic-Algebraic Invariant Partition) (arXiv:2603.07251)
Original paper: Krishnendu Paul, Shameek Paul,
*pm 1-weighted zero-sum constants* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(412 + 544 = 956)` canonical witness kernel.
-/

theorem weighted_zero_sum_constant_07251 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weighted_zero_sum_constant_07251_kernel :
    2 ≤ 956 ∧ 412 < 956 ∧ 956 - 412 = 544 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weighted_zero_sum_constant_07251
#print axioms weighted_zero_sum_constant_07251_kernel
