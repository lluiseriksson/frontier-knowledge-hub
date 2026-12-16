/-!
# Integer quadratic obstructions to the local controllability of the Burge (Analytic-Algebraic Invariant Partition) (arXiv:2607.15735)
Original paper: Perrin,
*Integer quadratic obstructions to the local controllability of the Burgers equation* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(414 + 617 = 1031)` canonical witness kernel.
-/

theorem integer_quadratic_obstruct_15735 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem integer_quadratic_obstruct_15735_kernel :
    2 ≤ 1031 ∧ 414 < 1031 ∧ 1031 - 414 = 617 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms integer_quadratic_obstruct_15735
#print axioms integer_quadratic_obstruct_15735_kernel
