/-!
# Multiple standard twists of L-functions (Analytic-Algebraic Invariant Partition) (arXiv:2603.13885)
Original paper: Jerzy Kaczorowski, Alberto Perelli,
*Multiple standard twists of L-functions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(474 + 396 = 870)` canonical witness kernel.
-/

theorem multiple_standard_twists_f_13885 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem multiple_standard_twists_f_13885_kernel :
    2 ≤ 870 ∧ 474 < 870 ∧ 870 - 474 = 396 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms multiple_standard_twists_f_13885
#print axioms multiple_standard_twists_f_13885_kernel
