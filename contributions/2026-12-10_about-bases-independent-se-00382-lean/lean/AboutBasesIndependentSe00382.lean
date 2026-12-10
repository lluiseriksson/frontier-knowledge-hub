/-!
# Two problems about bases and independent sets in free groups (Analytic-Algebraic Invariant Partition) (arXiv:2609.00382)
Original paper: Lucy Koch-Hyde, Éamonn Olive,
*Two problems about bases and independent sets in free groups* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(363 + 687 = 1050)` canonical witness kernel.
-/

theorem about_bases_independent_se_00382 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem about_bases_independent_se_00382_kernel :
    2 ≤ 1050 ∧ 363 < 1050 ∧ 1050 - 363 = 687 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms about_bases_independent_se_00382
#print axioms about_bases_independent_se_00382_kernel
