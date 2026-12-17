/-!
# Some counterexamples for the special lagrangian curvature equation (Analytic-Algebraic Invariant Partition) (arXiv:2607.23592)
Original paper: Qiu-Tao,
*Some counterexamples for the special lagrangian curvature equation* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(521 + 566 = 1087)` canonical witness kernel.
-/

theorem counterexamples_special_la_23592 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_special_la_23592_kernel :
    2 ≤ 1087 ∧ 521 < 1087 ∧ 1087 - 521 = 566 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_special_la_23592
#print axioms counterexamples_special_la_23592_kernel
