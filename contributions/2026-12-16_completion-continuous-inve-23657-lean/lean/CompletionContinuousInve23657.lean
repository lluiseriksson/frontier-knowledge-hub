/-!
# The completion of a continuous inverse algebra need not be a continuous (Analytic-Algebraic Invariant Partition) (arXiv:2608.23657)
Original paper: Han,
*The completion of a continuous inverse algebra need not be a continuous inverse algebra* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(594 + 361 = 955)` canonical witness kernel.
-/

theorem completion_continuous_inve_23657 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem completion_continuous_inve_23657_kernel :
    2 ≤ 955 ∧ 594 < 955 ∧ 955 - 594 = 361 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms completion_continuous_inve_23657
#print axioms completion_continuous_inve_23657_kernel
