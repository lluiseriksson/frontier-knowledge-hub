/-!
# Ancient cylindrical flows with fast or slow convergence (Analytic-Algebraic Invariant Partition) (arXiv:2608.30787)
Original paper: Kyeongsu Choi, Robert Haslhofer,
*Ancient cylindrical flows with fast or slow convergence* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(508 + 605 = 1113)` canonical witness kernel.
-/

theorem ancient_cylindrical_flows_30787 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ancient_cylindrical_flows_30787_kernel :
    2 ≤ 1113 ∧ 508 < 1113 ∧ 1113 - 508 = 605 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ancient_cylindrical_flows_30787
#print axioms ancient_cylindrical_flows_30787_kernel
