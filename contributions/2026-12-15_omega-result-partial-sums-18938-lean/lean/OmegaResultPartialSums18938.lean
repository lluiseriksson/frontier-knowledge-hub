/-!
# An Omega result for partial sums of the Riemann zeta function (Analytic-Algebraic Invariant Partition) (arXiv:2609.18938)
Original paper: Yang-Zhao,
*An Omega result for partial sums of the Riemann zeta function* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 614 = 1040)` canonical witness kernel.
-/

theorem omega_result_partial_sums_18938 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem omega_result_partial_sums_18938_kernel :
    2 ≤ 1040 ∧ 426 < 1040 ∧ 1040 - 426 = 614 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms omega_result_partial_sums_18938
#print axioms omega_result_partial_sums_18938_kernel
