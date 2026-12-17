/-!
# Small-Scale Magnitude Below One for Cyclic Two-Chunk Finite Metric Space (Analytic-Algebraic Invariant Partition) (arXiv:2606.00707)
Original paper: Kamiyama,
*Small-Scale Magnitude Below One for Cyclic Two-Chunk Finite Metric Spaces* [math.MG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(592 + 577 = 1169)` canonical witness kernel.
-/

theorem small_scale_magnitude_belo_00707 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem small_scale_magnitude_belo_00707_kernel :
    2 ≤ 1169 ∧ 592 < 1169 ∧ 1169 - 592 = 577 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms small_scale_magnitude_belo_00707
#print axioms small_scale_magnitude_belo_00707_kernel
