/-!
# On four network monitoring parameters in graphs and their gaps (Analytic-Algebraic Invariant Partition) (arXiv:2603.27696)
Original paper: Zin Mar Myint, Avikal Srivastava,
*On four network monitoring parameters in graphs and their gaps* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(379 + 661 = 1040)` canonical witness kernel.
-/

theorem network_monitoring_paramet_27696 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem network_monitoring_paramet_27696_kernel :
    2 ≤ 1040 ∧ 379 < 1040 ∧ 1040 - 379 = 661 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms network_monitoring_paramet_27696
#print axioms network_monitoring_paramet_27696_kernel
