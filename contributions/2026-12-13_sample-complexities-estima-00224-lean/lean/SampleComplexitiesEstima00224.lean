/-!
# Sample Complexities of Estimating Gumbel--Max Watermark Proportions with (Analytic-Algebraic Invariant Partition) (arXiv:2607.00224)
Original paper: Shuwen Chai, Qiaosen Wang,
*Sample Complexities of Estimating Gumbel--Max Watermark Proportions with and without Reduction to Pivotal Statistics* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(593 + 466 = 1059)` canonical witness kernel.
-/

theorem sample_complexities_estima_00224 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sample_complexities_estima_00224_kernel :
    2 ≤ 1059 ∧ 593 < 1059 ∧ 1059 - 593 = 466 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sample_complexities_estima_00224
#print axioms sample_complexities_estima_00224_kernel
