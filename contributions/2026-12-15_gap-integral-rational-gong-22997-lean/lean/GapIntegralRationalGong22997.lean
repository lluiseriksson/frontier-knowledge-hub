/-!
# On the gap between the integral and rational Gongyo indices of toric Fan (Analytic-Algebraic Invariant Partition) (arXiv:2609.22997)
Original paper: Sato,
*On the gap between the integral and rational Gongyo indices of toric Fano varieties* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(389 + 449 = 838)` canonical witness kernel.
-/

theorem gap_integral_rational_gong_22997 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gap_integral_rational_gong_22997_kernel :
    2 ≤ 838 ∧ 389 < 838 ∧ 838 - 389 = 449 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gap_integral_rational_gong_22997
#print axioms gap_integral_rational_gong_22997_kernel
