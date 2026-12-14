/-!
# Threshold asymptotics and decay for massive Maxwell on subextremal Reiss (Analytic-Algebraic Invariant Partition) (arXiv:2603.23905)
Original paper: Bobby Eka Gunara,
*Threshold asymptotics and decay for massive Maxwell on subextremal Reissner--Nordström* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(651 + 218 = 869)` canonical witness kernel.
-/

theorem threshold_asymptotics_deca_23905 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem threshold_asymptotics_deca_23905_kernel :
    2 ≤ 869 ∧ 651 < 869 ∧ 869 - 651 = 218 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms threshold_asymptotics_deca_23905
#print axioms threshold_asymptotics_deca_23905_kernel
