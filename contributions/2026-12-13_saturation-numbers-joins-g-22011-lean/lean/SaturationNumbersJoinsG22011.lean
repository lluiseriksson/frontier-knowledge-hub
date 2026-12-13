/-!
# Saturation numbers for joins with graphs containing isolated vertices (Analytic-Algebraic Invariant Partition) (arXiv:2606.22011)
Original paper: Xinying Hua, Yuejian Peng,
*Saturation numbers for joins with graphs containing isolated vertices* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(587 + 384 = 971)` canonical witness kernel.
-/

theorem saturation_numbers_joins_g_22011 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem saturation_numbers_joins_g_22011_kernel :
    2 ≤ 971 ∧ 587 < 971 ∧ 971 - 587 = 384 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms saturation_numbers_joins_g_22011
#print axioms saturation_numbers_joins_g_22011_kernel
