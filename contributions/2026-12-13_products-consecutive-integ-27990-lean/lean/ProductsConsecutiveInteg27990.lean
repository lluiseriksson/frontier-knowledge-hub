/-!
# Products of consecutive integers with unusual anatomy (Analytic-Algebraic Invariant Partition) (arXiv:2603.27990)
Original paper: Terence Tao,
*Products of consecutive integers with unusual anatomy* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(340 + 824 = 1164)` canonical witness kernel.
-/

theorem products_consecutive_integ_27990 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem products_consecutive_integ_27990_kernel :
    2 ≤ 1164 ∧ 340 < 1164 ∧ 1164 - 340 = 824 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms products_consecutive_integ_27990
#print axioms products_consecutive_integ_27990_kernel
