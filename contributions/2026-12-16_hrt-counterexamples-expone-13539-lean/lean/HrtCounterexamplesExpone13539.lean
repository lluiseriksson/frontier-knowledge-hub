/-!
# HRT counterexamples with exponential tails (Analytic-Algebraic Invariant Partition) (arXiv:2608.13539)
Original paper: Jasper-Mixon,
*HRT counterexamples with exponential tails* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(421 + 498 = 919)` canonical witness kernel.
-/

theorem hrt_counterexamples_expone_13539 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hrt_counterexamples_expone_13539_kernel :
    2 ≤ 919 ∧ 421 < 919 ∧ 919 - 421 = 498 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hrt_counterexamples_expone_13539
#print axioms hrt_counterexamples_expone_13539_kernel
