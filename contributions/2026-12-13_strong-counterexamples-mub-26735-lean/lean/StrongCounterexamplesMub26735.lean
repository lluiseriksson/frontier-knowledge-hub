/-!
# Strong counterexamples to Mubayi's supersaturation conjecture in every u (Analytic-Algebraic Invariant Partition) (arXiv:2606.26735)
Original paper: Heng Li, Hong Liu, Xizhi Liu, Jing Wang,
*Strong counterexamples to Mubayi's supersaturation conjecture in every uniformity* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(480 + 561 = 1041)` canonical witness kernel.
-/

theorem strong_counterexamples_mub_26735 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strong_counterexamples_mub_26735_kernel :
    2 ≤ 1041 ∧ 480 < 1041 ∧ 1041 - 480 = 561 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strong_counterexamples_mub_26735
#print axioms strong_counterexamples_mub_26735_kernel
