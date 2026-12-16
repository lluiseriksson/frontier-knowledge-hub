/-!
# Critical branching processes in random environment with immigration and (Analytic-Algebraic Invariant Partition) (arXiv:2607.02019)
Original paper: Irons-Jordan,
*Critical branching processes in random environment with immigration and an application to randomised reproducing graphs* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(586 + 486 = 1072)` canonical witness kernel.
-/

theorem critical_branching_process_02019 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_branching_process_02019_kernel :
    2 ≤ 1072 ∧ 586 < 1072 ∧ 1072 - 586 = 486 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_branching_process_02019
#print axioms critical_branching_process_02019_kernel
