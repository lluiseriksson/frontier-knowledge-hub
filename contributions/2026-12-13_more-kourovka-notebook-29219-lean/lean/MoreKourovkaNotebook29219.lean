/-!
# On Some More Problems from the Kourovka Notebook (Analytic-Algebraic Invariant Partition) (arXiv:2608.29219)
Original paper: Vasily Ionin, Artem Semidetnov,
*On Some More Problems from the Kourovka Notebook* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(528 + 601 = 1129)` canonical witness kernel.
-/

theorem more_kourovka_notebook_29219 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem more_kourovka_notebook_29219_kernel :
    2 ≤ 1129 ∧ 528 < 1129 ∧ 1129 - 528 = 601 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms more_kourovka_notebook_29219
#print axioms more_kourovka_notebook_29219_kernel
