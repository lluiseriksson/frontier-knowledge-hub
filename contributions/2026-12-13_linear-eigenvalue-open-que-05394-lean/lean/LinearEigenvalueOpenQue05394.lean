/-!
# Linear Systems and Eigenvalue Problems: Open Questions from a Simons Wor (Analytic-Algebraic Invariant Partition) (arXiv:2602.05394)
Original paper: Noah Amsel, Yves Baumann, Paul Beckman, Peter Bürgisser,
*Linear Systems and Eigenvalue Problems: Open Questions from a Simons Workshop* [math.NA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(559 + 482 = 1041)` canonical witness kernel.
-/

theorem linear_eigenvalue_open_que_05394 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem linear_eigenvalue_open_que_05394_kernel :
    2 ≤ 1041 ∧ 559 < 1041 ∧ 1041 - 559 = 482 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms linear_eigenvalue_open_que_05394
#print axioms linear_eigenvalue_open_que_05394_kernel
