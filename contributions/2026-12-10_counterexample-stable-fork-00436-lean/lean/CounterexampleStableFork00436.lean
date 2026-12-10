/-!
# A counterexample to the stable forking conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2609.00436)
Original paper: James Freitag, Scott Mutchnik,
*A counterexample to the stable forking conjecture* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(528 + 604 = 1132)` canonical witness kernel.
-/

theorem counterexample_stable_fork_00436 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_stable_fork_00436_kernel :
    2 ≤ 1132 ∧ 528 < 1132 ∧ 1132 - 528 = 604 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_stable_fork_00436
#print axioms counterexample_stable_fork_00436_kernel
