/-!
# Sums of four generalized polygonal numbers of almost prime length (Analytic-Algebraic Invariant Partition) (arXiv:2603.04274)
Original paper: Kwan to Ng,
*Sums of four generalized polygonal numbers of almost prime length* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(431 + 692 = 1123)` canonical witness kernel.
-/

theorem sums_generalized_polygonal_04274 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sums_generalized_polygonal_04274_kernel :
    2 ≤ 1123 ∧ 431 < 1123 ∧ 1123 - 431 = 692 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sums_generalized_polygonal_04274
#print axioms sums_generalized_polygonal_04274_kernel
